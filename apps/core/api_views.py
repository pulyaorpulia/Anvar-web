from django.http import Http404
from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView
from .models import SiteSettings, TeamMember, Achievement, Partner, Contact
from .serializers import (SiteSettingsSerializer, TeamMemberSerializer,
                          AchievementSerializer, PartnerSerializer, ContactSerializer)
from rest_framework.throttling import ScopedRateThrottle


class SiteSettingsAPIView(RetrieveAPIView):
    serializer_class = SiteSettingsSerializer

    def get_object(self):
        obj = SiteSettings.objects.first()   # jadvaldagi yagona qator
        if obj is None:
            raise Http404                    # admin hali sozlama kiritmagan bo'lsa 404
        return obj


class TeamListAPIView(ListAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer


class AchievementListAPIView(ListAPIView):
    queryset = Achievement.objects.all()
    serializer_class = AchievementSerializer


class PartnerListAPIView(ListAPIView):
    queryset = Partner.objects.all()
    serializer_class = PartnerSerializer

class ContactCreateAPIView(CreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    authentication_classes = []                 # ochiq endpoint, login kerak emas
    throttle_classes = [ScopedRateThrottle]     # spamdan himoya
    throttle_scope = 'contact'