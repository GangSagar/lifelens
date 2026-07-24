import os
import jwt
import requests
import time
import base64
from django.conf import settings
from django.contrib.auth.models import User
from django.contrib.auth.hashers import check_password
from rest_framework import authentication, exceptions
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicNumbers
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization
from apps.authentication.models import PersonalAPIKey

class ClerkJWTAuthentication(authentication.BaseAuthentication):
    _jwks_cache = {'keys': None, 'expiry': 0}
    CACHE_DURATION = 3600  # 1 hour cache

    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None

        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return None

        token = parts[1]
        
        # If it is a personal API key, let APIKeyAuthentication handle it
        if token.startswith('ll_live_'):
            return None

        try:
            payload = self.verify_token(token)
        except Exception as e:
            raise exceptions.AuthenticationFailed(
                detail={
                    "error": {
                        "code": "INVALID_TOKEN",
                        "message": f"Clerk token verification failed: {str(e)}",
                        "details": {"field": "Authorization", "reason": "JWT decode error"}
                    }
                }
            )

        clerk_id = payload.get('sub')
        if not clerk_id:
            raise exceptions.AuthenticationFailed(
                detail={
                    "error": {
                        "code": "INVALID_TOKEN",
                        "message": "Clerk token missing subject claim ('sub')",
                        "details": {"field": "Authorization", "reason": "Missing subject claim"}
                    }
                }
            )

        # Map Clerk JWT claims to User
        email = payload.get('email')
        if not email:
            # Clerk might store email in primary_email_address or email_address
            # If not present, fallback
            email = payload.get('primary_email_address') or f"{clerk_id}@lifelens.clerk"
        
        username = payload.get('username') or clerk_id

        user, created = User.objects.get_or_create(
            username=username,
            defaults={'email': email}
        )
        return (user, None)

    def verify_token(self, token):
        try:
            unverified_header = jwt.get_unverified_header(token)
        except Exception as e:
            raise exceptions.AuthenticationFailed("Failed to parse token header")

        kid = unverified_header.get('kid')
        if not kid:
            raise exceptions.AuthenticationFailed("Token header missing key ID ('kid')")

        public_key = self.get_public_key(kid)
        if not public_key:
            raise exceptions.AuthenticationFailed(f"No matching public key found for kid '{kid}'")

        try:
            decoded = jwt.decode(
                token,
                public_key,
                algorithms=['RS256'],
                options={"verify_aud": False}
            )
            return decoded
        except jwt.ExpiredSignatureError:
            raise exceptions.AuthenticationFailed("Token signature has expired")
        except jwt.InvalidSignatureError:
            raise exceptions.AuthenticationFailed("Token signature verification failed")
        except jwt.InvalidTokenError as e:
            raise exceptions.AuthenticationFailed(f"Invalid token: {str(e)}")

    def get_public_key(self, kid):
        jwks = self.get_jwks()
        for key_data in jwks.get('keys', []):
            if key_data.get('kid') == kid:
                n = self.decode_value(key_data['n'])
                e = self.decode_value(key_data['e'])

                numbers = RSAPublicNumbers(e, n)
                public_key = numbers.public_key(default_backend())
                pem = public_key.public_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PublicFormat.SubjectPublicKeyInfo
                )
                return pem
        return None

    def decode_value(self, val):
        rem = len(val) % 4
        if rem > 0:
            val += '=' * (4 - rem)
        return int.from_bytes(base64.urlsafe_b64decode(val), byteorder='big')

    def get_jwks(self):
        now = time.time()
        if not self._jwks_cache['keys'] or now > self._jwks_cache['expiry']:
            clerk_jwks_url = getattr(settings, 'CLERK_JWKS_URL', None)
            if not clerk_jwks_url:
                clerk_api = getattr(settings, 'CLERK_FRONTEND_API', os.environ.get('CLERK_FRONTEND_API'))
                if clerk_api:
                    clerk_jwks_url = f"https://{clerk_api}/.well-known/jwks.json"
                else:
                    # In test/local environments, we can mock it
                    # Let's check if settings has dummy JWKS keys
                    dummy_keys = getattr(settings, 'DUMMY_JWKS_KEYS', None)
                    if dummy_keys:
                        return dummy_keys
                    clerk_jwks_url = "http://localhost:8000/mock/jwks.json"
            
            try:
                response = requests.get(clerk_jwks_url, timeout=5)
                response.raise_for_status()
                self._jwks_cache['keys'] = response.json()
                self._jwks_cache['expiry'] = now + self.CACHE_DURATION
            except Exception as e:
                if self._jwks_cache['keys']:
                    return self._jwks_cache['keys']
                raise exceptions.AuthenticationFailed(f"Failed to fetch Clerk JWKS: {str(e)}")

        return self._jwks_cache['keys']

    def authenticate_header(self, request):
        return 'Bearer'



class APIKeyAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None

        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return None

        token = parts[1]
        
        # Verify it starts with the correct prefix format
        if not token.startswith('ll_live_'):
            return None

        # The prefix stored in the database is the first 12 characters, e.g. "ll_live_9a8f"
        # Let's extract the prefix
        if len(token) < 12:
            raise exceptions.AuthenticationFailed(
                detail={
                    "error": {
                        "code": "INVALID_TOKEN",
                        "message": "The provided credentials are either invalid or expired.",
                        "details": {"field": "Authorization", "reason": "Token too short"}
                    }
                }
            )

        prefix = token[:12]
        
        try:
            api_key = PersonalAPIKey.objects.get(prefix=prefix)
        except PersonalAPIKey.DoesNotExist:
            raise exceptions.AuthenticationFailed(
                detail={
                    "error": {
                        "code": "INVALID_TOKEN",
                        "message": "The provided credentials are either invalid or expired.",
                        "details": {"field": "Authorization", "reason": "API Key prefix mismatch"}
                    }
                }
            )

        if not api_key.is_active:
            raise exceptions.AuthenticationFailed(
                detail={
                    "error": {
                        "code": "INVALID_TOKEN",
                        "message": "The provided credentials are either invalid or expired.",
                        "details": {"field": "Authorization", "reason": "API Key is revoked"}
                    }
                }
            )

        if api_key.has_expired():
            raise exceptions.AuthenticationFailed(
                detail={
                    "error": {
                        "code": "INVALID_TOKEN",
                        "message": "The provided credentials are either invalid or expired.",
                        "details": {"field": "Authorization", "reason": "API Key has expired"}
                    }
                }
            )

        # Check hashed key
        if not check_password(token, api_key.hashed_key):
            raise exceptions.AuthenticationFailed(
                detail={
                    "error": {
                        "code": "INVALID_TOKEN",
                        "message": "The provided credentials are either invalid or expired.",
                        "details": {"field": "Authorization", "reason": "Key signature verification failed"}
                    }
                }
            )

        return (api_key.user, None)

    def authenticate_header(self, request):
        return 'Bearer'

