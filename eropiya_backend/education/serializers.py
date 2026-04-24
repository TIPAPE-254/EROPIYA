from rest_framework import serializers
from .models import Course, Module, Progress

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class ModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Module
        fields = '__all__'

class ProgressSerializer(serializers.ModelSerializer):
    module_title = serializers.CharField(source='module.title', read_only=True)
    course_title = serializers.CharField(source='module.course.title', read_only=True)

    class Meta:
        model = Progress
        fields = '__all__'

class UpdateProgressSerializer(serializers.Serializer):
    module_id = serializers.IntegerField()
    completed = serializers.BooleanField()