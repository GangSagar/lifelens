from rest_framework import viewsets, mixins, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.authentication.models import PersonalAPIKey
from apps.authentication.serializers import (
    PersonalAPIKeySerializer,
    PersonalAPIKeyCreateSerializer
)

class PersonalAPIKeyViewSet(mixins.ListModelMixin,
                            mixins.CreateModelMixin,
                            mixins.DestroyModelMixin,
                            viewsets.GenericViewSet):
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Only return keys belonging to the authenticated user
        return PersonalAPIKey.objects.filter(user=self.request.user, is_active=True).order_by('-created_at')

    def get_serializer_class(self):
        if self.action == 'create':
            return PersonalAPIKeyCreateSerializer
        return PersonalAPIKeySerializer

    def destroy(self, request, *args, **kwargs):
        # Instead of deleting, we deactivate the key (soft delete)
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
