from rest_framework import serializers
from .models import Student, CompletedCourse, OngoingCourse


class CompletedCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompletedCourse
        fields = ['id', 'name', 'department', 'description', 'grade']


class OngoingCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = OngoingCourse
        fields = ['id', 'name', 'department', 'description', 'remaining_seats']


class StudentSerializer(serializers.ModelSerializer):
    courses_enrolled = OngoingCourseSerializer(many=True, read_only=True)
    courses_completed = CompletedCourseSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = ['id', 'name', 'department', 'semester', 'courses_enrolled', 'courses_completed']