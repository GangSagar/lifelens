import uuid
from datetime import timedelta
from django.test import TestCase
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.utils import timezone
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from apps.authentication.models import PersonalAPIKey
from apps.activity.models import Bucket, Event
from apps.analytics.query_service import scrub_pii, AnalyticsQueryService
from apps.ai_engine.models import AISummary
from apps.ai_engine.providers import GeminiProvider, OllamaProvider

class TestPIIScrubbing(TestCase):
    def test_email_scrubbing(self):
        text = "Contact me at john.doe@company.org regarding the project."
        cleaned = scrub_pii(text)
        self.assertNotIn("john.doe@company.org", cleaned)
        self.assertIn("[EMAIL_REDACTED]", cleaned)

    def test_card_number_scrubbing(self):
        text = "Payment details 4532 1111 2222 3333 logged."
        cleaned = scrub_pii(text)
        self.assertNotIn("4532 1111 2222 3333", cleaned)
        self.assertIn("[CARD_REDACTED]", cleaned)

    def test_url_token_scrubbing(self):
        text = "Visited https://app.example.com/login?token=abc123secret&ref=dash"
        cleaned = scrub_pii(text)
        self.assertNotIn("abc123secret", cleaned)
        self.assertIn("token=[REDACTED]", cleaned)


class TestAnalyticsQueryService(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='analytics_user', password='password')
        self.bucket = Bucket.objects.create(
            user=self.user,
            client_id='aw-watcher-window_laptop',
            type='window',
            hostname='laptop',
            client_name='aw-watcher-window'
        )

    def test_zero_events_payload(self):
        service = AnalyticsQueryService(user=self.user)
        payload = service.get_daily_metrics_payload()
        self.assertEqual(payload['metrics']['total_screen_time_seconds'], 0)
        self.assertEqual(payload['metrics']['focus_score'], 0)
        self.assertEqual(payload['context_switches_count'], 0)
        self.assertEqual(len(payload['top_categories']), 0)

    def test_events_aggregation_and_focus_score(self):
        now = timezone.now()
        # Create Coding events (1.0 weight)
        Event.objects.create(
            bucket=self.bucket,
            timestamp=now - timedelta(minutes=60),
            duration=timedelta(seconds=1800), # 30 mins
            data={"app": "Code", "title": "services.py - user@example.com"},
            data_hash=str(uuid.uuid4())
        )
        # Create Slack event (0.3 weight)
        Event.objects.create(
            bucket=self.bucket,
            timestamp=now - timedelta(minutes=30),
            duration=timedelta(seconds=600), # 10 mins
            data={"app": "Slack", "title": "General Channel"},
            data_hash=str(uuid.uuid4())
        )

        service = AnalyticsQueryService(user=self.user, target_date=now.date())
        payload = service.get_daily_metrics_payload()

        self.assertEqual(payload['metrics']['total_screen_time_seconds'], 2400)
        self.assertGreater(payload['metrics']['focus_score'], 0)
        self.assertEqual(payload['context_switches_count'], 1)
        
        # Verify PII was scrubbed in title sample
        code_app = next(a for a in payload['top_apps'] if a['app'] == 'Code')
        self.assertIn("[EMAIL_REDACTED]", code_app['titles_sampled'][0])


class TestAIProviders(TestCase):
    def test_gemini_zero_activity(self):
        provider = GeminiProvider()
        empty_payload = {
            "metrics": {"total_screen_time_seconds": 0, "focus_score": 0},
            "top_categories": [],
            "top_apps": []
        }
        summary = provider.generate_summary(empty_payload)
        self.assertEqual(summary, "No activity recorded today.")

    def test_gemini_active_summary(self):
        provider = GeminiProvider()
        active_payload = {
            "metrics": {"total_screen_time_seconds": 18000, "focus_score": 85},
            "top_categories": [{"category": "Coding", "seconds": 14400}],
            "top_apps": [{"app": "Code", "seconds": 14400, "titles_sampled": ["services.py"]}]
        }
        summary = provider.generate_summary(active_payload)
        self.assertIn("Today's Focus Overview", summary)
        self.assertIn("Recommendations", summary)

    def test_ollama_zero_activity(self):
        provider = OllamaProvider()
        empty_payload = {
            "metrics": {"total_screen_time_seconds": 0, "focus_score": 0},
            "top_categories": [],
            "top_apps": []
        }
        summary = provider.generate_summary(empty_payload)
        self.assertEqual(summary, "No activity recorded today.")


class TestAISummaryView(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='ai_user', password='password')
        self.plaintext_key = "ll_live_9a8f7823f9823f01bc45672abcd1234f"
        self.prefix = self.plaintext_key[:12]
        self.hashed_key = make_password(self.plaintext_key)
        self.api_key = PersonalAPIKey.objects.create(
            user=self.user,
            name='Test Key AI',
            prefix=self.prefix,
            hashed_key=self.hashed_key
        )
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.plaintext_key}')

    def test_get_ai_summary(self):
        url = reverse('ai-summary')
        response = self.client.get(url)
        self.assertIn(response.status_code, [status.HTTP_200_OK, status.HTTP_201_CREATED])
        self.assertIn('summary_text', response.data)
        self.assertEqual(AISummary.objects.count(), 1)

    def test_generate_ai_summary_post(self):
        url = reverse('ai-summary-generate')
        response = self.client.post(url, format='json')
        self.assertIn(response.status_code, [status.HTTP_200_OK, status.HTTP_201_CREATED])
        self.assertIn('summary_text', response.data)

