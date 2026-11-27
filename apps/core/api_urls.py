from django.urls import path
from .api_views import (SiteSettingsAPIView, TeamListAPIView,
                        AchievementListAPIView, PartnerListAPIView,
                        ContactCreateAPIView)

urlpatterns = [
    path('settings/', SiteSettingsAPIView.as_view()),
    path('team/', TeamListAPIView.as_view()),
    path('achievements/', AchievementListAPIView.as_view()),
    path('partners/', PartnerListAPIView.as_view()),
    path('contact/', ContactCreateAPIView.as_view()),
]