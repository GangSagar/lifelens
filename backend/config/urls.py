"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.authentication.views import PersonalAPIKeyViewSet
from apps.sync.views import EventIngestionView
from apps.ai_engine.views import AISummaryView

router = DefaultRouter()
router.register(r'auth/keys', PersonalAPIKeyViewSet, basename='auth-keys')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/sync/events/', EventIngestionView.as_view(), name='sync-events'),
    path('api/v1/analytics/summary/', AISummaryView.as_view(), name='ai-summary'),
    path('api/v1/analytics/summary/generate/', AISummaryView.as_view(), name='ai-summary-generate'),
    path('api/v1/', include(router.urls)),
]



