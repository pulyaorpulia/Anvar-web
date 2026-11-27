from rest_framework import serializers
from .models import Service, Project, ProjectImage


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['id', 'icon', 'title', 'description']

class ProjectImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectImage
        fields = ['id', 'image_gallery']


class ProjectListSerializer(serializers.ModelSerializer):
    # 'logo' o'rniga 'Logotip' ham yuborish uchun (frontend'da tayyor nom ko'rsatiladi)
    category_display = serializers.CharField(source='get_category_display', read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'title', 'slug', 'category', 'category_display',
                  'short_description', 'image', 'is_featured']


class ProjectDetailSerializer(ProjectListSerializer):
    # ichma-ich serializer: loyiha ichida uning galereyasi ham chiqadi
    images = ProjectImageSerializer(many=True, read_only=True)

    class Meta(ProjectListSerializer.Meta):
        fields = ProjectListSerializer.Meta.fields + ['description', 'images', 'created_at']