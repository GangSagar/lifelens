import json
import hashlib
from datetime import timedelta, timezone as datetime_timezone
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from apps.activity.models import Bucket, Event

class SyncEventService:
    def __init__(self, user):
        self.user = user

    def process_ingestion_batch(self, batch_payload: dict) -> dict:
        client_id = batch_payload['client_id']
        events_data = batch_payload['events']
        client_time = batch_payload.get('client_time')

        # 1. Resolve or create Bucket
        # Split client_id to guess type (fallback to window if not matched)
        bucket_type = 'window'
        for choice_val, _ in Bucket.TYPE_CHOICES:
            if choice_val in client_id.lower():
                bucket_type = choice_val
                break

        # Guess hostname from client_id (e.g. aw-watcher-window_dev-laptop -> dev-laptop)
        hostname = 'unknown'
        if '_' in client_id:
            hostname = client_id.split('_')[-1]

        bucket, created = Bucket.objects.get_or_create(
            client_id=client_id,
            defaults={
                'user': self.user,
                'type': bucket_type,
                'hostname': hostname,
                'client_name': 'auto-registered',
                'metadata': {}
            }
        )

        # 2. Clock Drift Correction
        drift_delta = timedelta(0)
        client_time_dt = parse_datetime(client_time) if client_time else None
        if client_time_dt:
            server_now = timezone.now()
            drift_seconds = (server_now - client_time_dt).total_seconds()
            if abs(drift_seconds) > 5.0:
                drift_delta = timedelta(seconds=drift_seconds)
        elif events_data:
            # If no client_time is sent, use the max event timestamp as proxy
            max_event_time = max(parse_datetime(e['timestamp']) for e in events_data)
            server_now = timezone.now()
            drift_seconds = (server_now - max_event_time).total_seconds()
            # If drift is extremely large (e.g. syncing old backlog), don't treat it as drift
            if 5.0 < drift_seconds < 86400.0:  # within 1 day
                drift_delta = timedelta(seconds=drift_seconds)

        event_instances = []
        for e_data in events_data:
            orig_timestamp = parse_datetime(e_data['timestamp'])
            
            # Apply clock drift adjustment
            adjusted_timestamp = orig_timestamp + drift_delta
            
            # Convert to strict UTC timezone
            utc_timestamp = adjusted_timestamp.astimezone(datetime_timezone.utc)
            
            # Timezone Normalization: Extract offset string (e.g. +05:30)
            offset_delta = orig_timestamp.utcoffset()
            offset_str = "+00:00"
            if offset_delta is not None:
                offset_seconds = offset_delta.total_seconds()
                hours = int(offset_seconds // 3600)
                minutes = int((offset_seconds % 3600) // 60)
                sign = '+' if offset_seconds >= 0 else '-'
                offset_str = f"{sign}{abs(hours):02d}:{abs(minutes):02d}"

            # Merge offset into data payload
            data_payload = dict(e_data['data'])
            if 'timezone_offset' not in data_payload:
                data_payload['timezone_offset'] = offset_str

            # Serialize data payload with sorted keys for consistent hashing
            serialized_data = json.dumps(data_payload, sort_keys=True)
            
            # 3. Deduplication Hash Generation
            # Format: bucket_id:timestamp_iso:duration_seconds:data_json
            # Use raw float duration for hashing to avoid duration format differences
            duration_sec = float(e_data['duration'])
            hash_input = f"{bucket.id}:{utc_timestamp.isoformat()}:{duration_sec}:{serialized_data}"
            data_hash = hashlib.sha256(hash_input.encode('utf-8')).hexdigest()

            event_instances.append(
                Event(
                    id=e_data['id'],
                    bucket=bucket,
                    timestamp=utc_timestamp,
                    duration=timedelta(seconds=duration_sec),
                    data=data_payload,
                    data_hash=data_hash
                )
            )

        if not event_instances:
            return {
                "status": "success",
                "received": 0,
                "inserted": 0,
                "skipped": 0
            }

        # Query existing hashes to calculate skipped/inserted counts
        incoming_hashes = [e.data_hash for e in event_instances]
        existing_hashes = set(
            Event.objects.filter(
                bucket=bucket,
                data_hash__in=incoming_hashes
            ).values_list('data_hash', flat=True)
        )

        new_events = [e for e in event_instances if e.data_hash not in existing_hashes]

        if new_events:
            Event.objects.bulk_create(new_events)

        total_received = len(event_instances)
        total_inserted = len(new_events)
        total_skipped = total_received - total_inserted

        return {
            "status": "success",
            "received": total_received,
            "inserted": total_inserted,
            "skipped": total_skipped
        }
