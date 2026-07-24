from datetime import datetime
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from apps.ai_engine.models import AISummary
from apps.analytics.query_service import AnalyticsQueryService
from apps.ai_engine.providers import GeminiProvider, OllamaProvider

class AISummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        date_param = request.query_params.get('date')
        if date_param:
            try:
                target_date = datetime.strptime(date_param, '%Y-%m-%d').date()
            except ValueError:
                return Response(
                    {"error": {"code": "INVALID_DATE", "message": "Date must be in YYYY-MM-DD format."}},
                    status=status.HTTP_400_BAD_REQUEST
                )
        else:
            target_date = timezone.now().date()

        # Check existing summary
        summary_obj = AISummary.objects.filter(
            user=request.user,
            date=target_date,
            summary_type='daily'
        ).first()

        if summary_obj:
            return Response({
                "id": str(summary_obj.id),
                "date": summary_obj.date.strftime('%Y-%m-%d'),
                "summary_type": summary_obj.summary_type,
                "focus_score": summary_obj.focus_score,
                "summary_text": summary_obj.summary_text,
                "metrics_payload": summary_obj.metrics_payload,
                "created_at": summary_obj.created_at.isoformat()
            })

        # Generate on the fly if not exists
        return self._generate_and_save(request.user, target_date)

    def post(self, request, *args, **kwargs):
        date_param = request.data.get('date') or request.query_params.get('date')
        if date_param:
            try:
                target_date = datetime.strptime(date_param, '%Y-%m-%d').date()
            except ValueError:
                return Response(
                    {"error": {"code": "INVALID_DATE", "message": "Date must be in YYYY-MM-DD format."}},
                    status=status.HTTP_400_BAD_REQUEST
                )
        else:
            target_date = timezone.now().date()

        return self._generate_and_save(request.user, target_date)

    def _generate_and_save(self, user, target_date):
        query_service = AnalyticsQueryService(user=user, target_date=target_date)
        metrics_payload = query_service.get_daily_metrics_payload()

        provider = GeminiProvider()
        summary_text = provider.generate_summary(metrics_payload)
        focus_score = metrics_payload.get('metrics', {}).get('focus_score', 0)

        summary_obj, created = AISummary.objects.update_or_create(
            user=user,
            date=target_date,
            summary_type='daily',
            defaults={
                'focus_score': focus_score,
                'summary_text': summary_text,
                'metrics_payload': metrics_payload
            }
        )

        return Response({
            "id": str(summary_obj.id),
            "date": summary_obj.date.strftime('%Y-%m-%d'),
            "summary_type": summary_obj.summary_type,
            "focus_score": summary_obj.focus_score,
            "summary_text": summary_obj.summary_text,
            "metrics_payload": summary_obj.metrics_payload,
            "created_at": summary_obj.created_at.isoformat()
        }, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
