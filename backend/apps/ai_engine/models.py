import uuid
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class AISummary(models.Model):
    TYPE_CHOICES = [
        ('daily', 'Daily Summary'),
        ('weekly', 'Weekly Summary'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ai_summaries')
    date = models.DateField(default=timezone.now)
    summary_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='daily')
    focus_score = models.IntegerField(default=0)
    summary_text = models.TextField()
    metrics_payload = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']
        unique_together = ['user', 'date', 'summary_type']

    def __str__(self):
        return f"{self.user.username} - {self.summary_type} - {self.date}"
