from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.throttling import ScopedRateThrottle
from apps.sync.serializers import EventBatchSerializer
from apps.sync.services import SyncEventService

class EventIngestionView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'ingest'

    def post(self, request, *args, **kwargs):
        serializer = EventBatchSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                data={
                    "error": {
                        "code": "INVALID_PAYLOAD",
                        "message": "The request payload failed validation checks.",
                        "details": serializer.errors
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        service = SyncEventService(request.user)
        try:
            result = service.process_ingestion_batch(serializer.validated_data)
            return Response(data=result, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response(
                data={
                    "error": {
                        "code": "INTERNAL_SERVER_ERROR",
                        "message": "An error occurred while processing the event batch.",
                        "details": {"exception": str(e)}
                    }
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
