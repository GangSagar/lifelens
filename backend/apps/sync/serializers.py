from rest_framework import serializers
from django.utils.dateparse import parse_datetime

class EventSerializer(serializers.Serializer):
    id = serializers.UUIDField(required=True)
    timestamp = serializers.CharField(required=True)  # String to preserve timezone offset
    duration = serializers.FloatField(required=True)
    data = serializers.JSONField(required=True)

    def validate_timestamp(self, value):
        dt = parse_datetime(value)
        if not dt:
            raise serializers.ValidationError("Invalid ISO-8601 datetime format.")
        return value

class EventBatchSerializer(serializers.Serializer):
    client_id = serializers.CharField(required=True)
    client_time = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    events = serializers.ListField(
        child=EventSerializer(),
        required=True,
        allow_empty=True
    )

    def validate_client_time(self, value):
        if value:
            dt = parse_datetime(value)
            if not dt:
                raise serializers.ValidationError("Invalid ISO-8601 datetime format.")
        return value

