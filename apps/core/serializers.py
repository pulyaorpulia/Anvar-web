from rest_framework import serializers
from .models import SiteSettings, TeamMember, Achievement, Partner, Contact


class SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = ['phone', 'phone2', 'email', 'address', 'telegram', 'instagram',
                  'hero_image', 'about_image', 'logo', 'favicon',
                  'map_embed_url', 'demo_video', 'icon_image']


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = ['id', 'name', 'role', 'photo']


class AchievementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Achievement
        fields = ['id', 'icon', 'number', 'label']


class PartnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Partner
        fields = ['id', 'name', 'logo', 'website']


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'phone', 'message']   # faqat shular