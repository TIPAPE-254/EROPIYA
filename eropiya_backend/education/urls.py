from django.urls import path
from .views import CoursesView, ModulesView, ProgressView

urlpatterns = [
    path('courses/', CoursesView.as_view(), name='courses'),
    path('courses/<int:course_id>/modules/', ModulesView.as_view(), name='modules'),
    path('progress/', ProgressView.as_view(), name='progress'),
]