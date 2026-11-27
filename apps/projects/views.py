from django.shortcuts import render, get_object_or_404
from .models import Project, Service
from rest_framework.generics import ListAPIView, RetrieveAPIView
from .serializers import ServiceSerializer, ProjectListSerializer, ProjectDetailSerializer


def project_list(request):
    category = request.GET.get('category', '')  # ➕ filter
    projects = Project.objects.all()
    if category:
        projects = projects.filter(category=category)

    context = {
        'projects': projects,
        'services': Service.objects.all(),
        'current_category': category,
        'categories': Project.CATEGORY_CHOICES,
    }
    return render(request, 'projects/project_list.html', context)


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    related = Project.objects.filter(category=project.category).exclude(slug=slug)[:3]  # ➕
    context = {
        'project': project,
        'related': related,
    }
    return render(request, 'projects/project_detail.html', context)


def project_extra(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'projects/project_extra.html', {'project': project})

class ServiceListAPIView(ListAPIView):
    queryset = Service.objects.all()      # bazadan nimani olamiz
    serializer_class = ServiceSerializer   # qanday JSON qilamiz


class ProjectListAPIView(ListAPIView):
    serializer_class = ProjectListSerializer

    def get_queryset(self):
        qs = Project.objects.all()
        category = self.request.query_params.get('category')   # /api/projects/?category=logo
        if category:
            qs = qs.filter(category=category)
        if self.request.query_params.get('featured') == 'true':  # /api/projects/?featured=true
            qs = qs.filter(is_featured=True)
        return qs


class ProjectDetailAPIView(RetrieveAPIView):
    queryset = Project.objects.prefetch_related('images')
    serializer_class = ProjectDetailSerializer
    lookup_field = 'slug'     # id emas, slug bo'yicha topadi