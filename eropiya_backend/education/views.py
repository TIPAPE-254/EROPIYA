from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Course, Module, Progress
from .serializers import CourseSerializer, ModuleSerializer, ProgressSerializer, UpdateProgressSerializer

class CoursesView(generics.ListAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class ModulesView(generics.ListAPIView):
    serializer_class = ModuleSerializer

    def get_queryset(self):
        course_id = self.kwargs['course_id']
        return Module.objects.filter(course_id=course_id)

class ProgressView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = ProgressSerializer

    def get_queryset(self):
        return Progress.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = UpdateProgressSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        module_id = serializer.validated_data['module_id']
        completed = serializer.validated_data['completed']

        progress, created = Progress.objects.get_or_create(
            user=request.user,
            module_id=module_id,
            defaults={'completed': completed}
        )
        if not created:
            progress.completed = completed
            progress.save()

        return Response(ProgressSerializer(progress).data, status=status.HTTP_201_CREATED)
