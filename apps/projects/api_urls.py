from django.urls import path
from .views import ServiceListAPIView, ProjectListAPIView, ProjectDetailAPIView

urlpatterns = [
    path('services/', ServiceListAPIView.as_view()),
    path('projects/', ProjectListAPIView.as_view()),
    path('projects/<slug:slug>/', ProjectDetailAPIView.as_view()),
]