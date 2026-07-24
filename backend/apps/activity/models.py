import uuid
from django.db import models
from django.contrib.auth.models import User

class Bucket(models.Model):
    TYPE_CHOICES = [
        ('window', 'Window'),
        ('afk', 'AFK'),
        ('coding', 'Coding'),
        ('browser', 'Browser'),
        ('media', 'Media'),
        ('gaming', 'Gaming'),
        ('music', 'Music'),
        ('input', 'Input'),
        ('utilization', 'Utilization'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='buckets')
    client_id = models.CharField(max_length=255, unique=True)
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    hostname = models.CharField(max_length=255)
    client_name = models.CharField(max_length=255)
    metadata = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"{self.client_id} ({self.type})"

class Event(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    bucket = models.ForeignKey(Bucket, on_delete=models.CASCADE, related_name='events')
    timestamp = models.DateTimeField(db_index=True)
    duration = models.DurationField()
    data = models.JSONField()
    data_hash = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=['bucket', '-timestamp']),
        ]

    def __str__(self):
        return f"Event {self.id} in {self.bucket.client_id} at {self.timestamp}"
