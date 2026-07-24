import uuid
import hashlib
import json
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

class TestAuthentication(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='password')
        
        # Create an active API key
        self.plaintext_key = "ll_live_bb817823f9823f01bc45672abcd1234f"
        self.prefix = self.plaintext_key[:12]
        self.hashed_key = make_password(self.plaintext_key)
        
        self.api_key = PersonalAPIKey.objects.create(
            user=self.user,
            name='Test Key',
            prefix=self.prefix,
            hashed_key=self.hashed_key
        )

    def test_api_key_auth_success(self):
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.plaintext_key}')
        url = reverse('sync-events')
        data = {
            "client_id": "aw-watcher-window_dev-laptop",
            "events": []
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_api_key_revoked_fails(self):
        self.api_key.is_active = False
        self.api_key.save()

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.plaintext_key}')
        url = reverse('sync-events')
        data = {
            "client_id": "aw-watcher-window_dev-laptop",
            "events": []
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(response.data['error']['code'], 'INVALID_TOKEN')

    def test_api_key_expired_fails(self):
        self.api_key.expires_at = timezone.now() - timedelta(days=1)
        self.api_key.save()

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.plaintext_key}')
        url = reverse('sync-events')
        data = {
            "client_id": "aw-watcher-window_dev-laptop",
            "events": []
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(response.data['error']['code'], 'INVALID_TOKEN')


class TestSyncEngine(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser2', password='password')
        
        # API Key
        self.plaintext_key = "ll_live_9a8f7823f9823f01bc45672abcd1234f"
        self.prefix = self.plaintext_key[:12]
        self.hashed_key = make_password(self.plaintext_key)
        self.api_key = PersonalAPIKey.objects.create(
            user=self.user,
            name='Test Key 2',
            prefix=self.prefix,
            hashed_key=self.hashed_key
        )
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.plaintext_key}')
        self.url = reverse('sync-events')

    def test_events_ingestion_and_bucket_creation(self):
        event_id = str(uuid.uuid4())
        timestamp_str = "2026-07-05T16:00:00.000Z"
        
        data = {
            "client_id": "aw-watcher-window_dev-laptop",
            "events": [
                {
                    "id": event_id,
                    "timestamp": timestamp_str,
                    "duration": 30.5,
                    "data": {
                        "app": "Code",
                        "title": "LLD.md - LifeLens"
                    }
                }
            ]
        }
        
        # Verify no bucket or events exist
        self.assertEqual(Bucket.objects.count(), 0)
        self.assertEqual(Event.objects.count(), 0)

        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['inserted'], 1)
        self.assertEqual(response.data['skipped'], 0)

        # Verify bucket and event got created
        self.assertEqual(Bucket.objects.count(), 1)
        self.assertEqual(Event.objects.count(), 1)
        
        bucket = Bucket.objects.first()
        self.assertEqual(bucket.client_id, "aw-watcher-window_dev-laptop")
        self.assertEqual(bucket.type, "window")
        self.assertEqual(bucket.hostname, "dev-laptop")

        event = Event.objects.first()
        self.assertEqual(str(event.id), event_id)
        self.assertEqual(event.duration, timedelta(seconds=30.5))
        self.assertEqual(event.data['app'], "Code")

    def test_events_deduplication(self):
        event_id = str(uuid.uuid4())
        timestamp_str = "2026-07-05T16:00:00.000Z"
        payload = {
            "client_id": "aw-watcher-window_dev-laptop",
            "events": [
                {
                    "id": event_id,
                    "timestamp": timestamp_str,
                    "duration": 30.5,
                    "data": {
                        "app": "Code",
                        "title": "LLD.md - LifeLens"
                    }
                }
            ]
        }

        # Send first time
        response1 = self.client.post(self.url, payload, format='json')
        self.assertEqual(response1.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response1.data['inserted'], 1)
        self.assertEqual(response1.data['skipped'], 0)
        self.assertEqual(Event.objects.count(), 1)

        # Send second time (identical payload)
        response2 = self.client.post(self.url, payload, format='json')
        self.assertEqual(response2.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response2.data['inserted'], 0)
        self.assertEqual(response2.data['skipped'], 1)
        
        # Verify event count is still 1
        self.assertEqual(Event.objects.count(), 1)

    def test_timezone_normalization(self):
        event_id = str(uuid.uuid4())
        # UTC+5:30 timestamp
        timestamp_str = "2026-07-05T16:00:00.000+05:30"
        
        payload = {
            "client_id": "aw-watcher-window_dev-laptop",
            "events": [
                {
                    "id": event_id,
                    "timestamp": timestamp_str,
                    "duration": 30.0,
                    "data": {
                        "app": "Code"
                    }
                }
            ]
        }

        response = self.client.post(self.url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        event = Event.objects.first()
        # Verify timestamp in database is normalized to UTC (16:00:00 - 05:30 = 10:30:00 UTC)
        self.assertEqual(event.timestamp.hour, 10)
        self.assertEqual(event.timestamp.minute, 30)
        
        # Verify original timezone offset is stored in data payload
        self.assertEqual(event.data['timezone_offset'], "+05:30")

    def test_clock_drift_correction(self):
        # Setup event with timestamp 2 minutes (120 seconds) in the future relative to client_time
        # client_time will be set to current time, and event timestamp is 120 seconds behind
        server_now = timezone.now()
        client_time = server_now - timedelta(minutes=2) # Client clock is 2 minutes slow
        
        event_id = str(uuid.uuid4())
        event_timestamp = client_time + timedelta(seconds=10) # 10s into client's timeline

        payload = {
            "client_id": "aw-watcher-window_dev-laptop",
            "client_time": client_time.isoformat(),
            "events": [
                {
                    "id": event_id,
                    "timestamp": event_timestamp.isoformat(),
                    "duration": 30.0,
                    "data": {
                        "app": "Code"
                    }
                }
            ]
        }

        response = self.client.post(self.url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        event = Event.objects.first()
        # Without drift correction, event timestamp would be client_time + 10s
        # With drift correction, it should be adjusted by the 2 minute drift (so server_now - 2m + 2m + 10s = server_now + 10s)
        expected_time = server_now - timedelta(minutes=2) + timedelta(minutes=2) + timedelta(seconds=10)
        
        # Difference should be negligible (under 2 seconds)
        time_diff = abs((event.timestamp - expected_time).total_seconds())
        self.assertLess(time_diff, 2.0)
