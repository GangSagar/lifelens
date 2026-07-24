import secrets
from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from apps.authentication.models import PersonalAPIKey

class PersonalAPIKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = PersonalAPIKey
        fields = ['id', 'name', 'prefix', 'created_at', 'expires_at', 'is_active']
        read_only_fields = ['id', 'prefix', 'created_at', 'expires_at', 'is_active']


class PersonalAPIKeyCreateSerializer(serializers.ModelSerializer):
    secret_key = serializers.SerializerMethodField()

    class Meta:
        model = PersonalAPIKey
        fields = ['id', 'name', 'prefix', 'created_at', 'expires_at', 'secret_key']
        read_only_fields = ['id', 'prefix', 'created_at', 'expires_at', 'secret_key']

    def create(self, validated_data):
        user = self.context['request'].user
        name = validated_data['name']
        
        # Generate 32 hex character key
        # Total length: 8 (ll_live_) + 32 = 40 characters
        secret_part = secrets.token_hex(16)  # 16 bytes = 32 hex chars
        plaintext_key = f"ll_live_{secret_part}"
        
        # Prefix is the first 12 characters, e.g. "ll_live_9a8f"
        prefix = plaintext_key[:12]
        
        # Hash the key using PBKDF2
        hashed_key = make_password(plaintext_key)
        
        api_key = PersonalAPIKey.objects.create(
            user=user,
            name=name,
            prefix=prefix,
            hashed_key=hashed_key
        )
        
        # Cache plaintext key temporarily on the object so SerializerMethodField can read it
        api_key._plaintext_key = plaintext_key
        return api_key

    def get_secret_key(self, obj):
        return getattr(obj, '_plaintext_key', None)
