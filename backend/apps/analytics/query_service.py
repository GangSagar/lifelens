import re
from datetime import datetime, time, timedelta
from django.utils import timezone
from apps.activity.models import Event, Bucket

def scrub_pii(text: str) -> str:
    if not text:
        return ""
    
    # 1. Emails
    text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[EMAIL_REDACTED]', text)
    
    # 2. Credit Card / Sensitive Account Numbers (13-19 digits)
    text = re.sub(r'\b(?:\d[ -]*?){13,19}\b', '[CARD_REDACTED]', text)
    
    # 3. Sensitive URL Query Params
    text = re.sub(r'([?&](?:token|key|auth|password|access_token|secret)=)[^&\s]+', r'\1[REDACTED]', text)
    
    return text


class AnalyticsQueryService:
    CATEGORY_WEIGHTS = {
        'Coding': 1.0,
        'Writing': 0.8,
        'Research': 0.5,
        'Communication': 0.3,
        'Entertainment': 0.0,
        'Idle': 0.0,
        'General': 0.5,
    }

    def __init__(self, user, target_date=None, timezone_str="UTC+5:30"):
        self.user = user
        self.target_date = target_date or timezone.now().date()
        self.timezone_str = timezone_str

    def _classify_category(self, app_name: str, bucket_type: str) -> str:
        app = (app_name or '').lower()
        b_type = (bucket_type or '').lower()

        if b_type == 'afk' or app == 'afk':
            return 'Idle'
        if 'code' in app or 'cursor' in app or 'terminal' in app or 'iterm' in app or b_type == 'coding':
            return 'Coding'
        if 'obsidian' in app or 'notion' in app or 'word' in app or b_type == 'writing':
            return 'Writing'
        if 'slack' in app or 'discord' in app or 'teams' in app or 'telegram' in app or 'whatsapp' in app:
            return 'Communication'
        if 'spotify' in app or 'steam' in app or 'netflix' in app or 'youtube' in app or 'vlc' in app or b_type in ['media', 'gaming', 'music']:
            return 'Entertainment'
        if 'chrome' in app or 'firefox' in app or 'safari' in app or 'edge' in app or b_type == 'browser':
            return 'Research'
        
        return 'General'

    def get_daily_metrics_payload(self) -> dict:
        date_str = self.target_date.strftime('%Y-%m-%d')
        
        # Start and end of the target date in UTC
        start_datetime = timezone.make_aware(datetime.combine(self.target_date, time.min))
        end_datetime = timezone.make_aware(datetime.combine(self.target_date, time.max))

        # Query events for the user
        events = Event.objects.filter(
            bucket__user=self.user,
            timestamp__gte=start_datetime,
            timestamp__lte=end_datetime
        ).select_related('bucket').order_by('timestamp')

        if not events.exists():
            return {
                "date": date_str,
                "timezone": self.timezone_str,
                "metrics": {
                    "total_screen_time_seconds": 0,
                    "idle_time_seconds": 0,
                    "focus_score": 0
                },
                "top_categories": [],
                "top_apps": [],
                "context_switches_count": 0
            }

        total_screen_time = 0.0
        idle_time = 0.0
        context_switches = 0
        last_app = None

        category_times = {}
        app_times = {}
        app_titles = {}

        for event in events:
            duration_sec = event.duration.total_seconds()
            if duration_sec <= 0:
                continue

            app_name = event.data.get('app') or event.bucket.client_name or 'Unknown App'
            raw_title = event.data.get('title') or ''
            clean_title = scrub_pii(raw_title)
            category = self._classify_category(app_name, event.bucket.type)

            if category == 'Idle':
                idle_time += duration_sec
            else:
                total_screen_time += duration_sec

            # Context switches
            if last_app and last_app != app_name and category != 'Idle':
                context_switches += 1
            if category != 'Idle':
                last_app = app_name

            # Category aggregations
            category_times[category] = category_times.get(category, 0.0) + duration_sec

            # App aggregations
            app_times[app_name] = app_times.get(app_name, 0.0) + duration_sec
            if app_name not in app_titles:
                app_titles[app_name] = []
            if clean_title and clean_title not in app_titles[app_name] and len(app_titles[app_name]) < 3:
                app_titles[app_name].append(clean_title)

        # Focus Score Calculation
        total_active_seconds = total_screen_time
        weighted_seconds = sum(
            sec * self.CATEGORY_WEIGHTS.get(cat, 0.5)
            for cat, sec in category_times.items()
            if cat != 'Idle'
        )

        raw_score = (weighted_seconds / total_active_seconds * 100.0) if total_active_seconds > 0 else 0.0
        
        # Context switch penalty (if > 30 switches per hour of active screen time)
        screen_time_hours = total_active_seconds / 3600.0
        switches_per_hour = (context_switches / screen_time_hours) if screen_time_hours > 0 else 0
        penalty = 10.0 if switches_per_hour > 30 else 0.0

        focus_score = max(0, min(100, round(raw_score - penalty)))

        # Format Top Categories (sorted by duration desc)
        top_categories = [
            {"category": cat, "seconds": int(sec)}
            for cat, sec in sorted(category_times.items(), key=lambda x: x[1], reverse=True)
        ]

        # Format Top Apps (sorted by duration desc)
        top_apps = [
            {
                "app": app,
                "seconds": int(sec),
                "titles_sampled": app_titles.get(app, [])
            }
            for app, sec in sorted(app_times.items(), key=lambda x: x[1], reverse=True)[:5]
        ]

        return {
            "date": date_str,
            "timezone": self.timezone_str,
            "metrics": {
                "total_screen_time_seconds": int(total_screen_time),
                "idle_time_seconds": int(idle_time),
                "focus_score": focus_score
            },
            "top_categories": top_categories,
            "top_apps": top_apps,
            "context_switches_count": context_switches
        }
