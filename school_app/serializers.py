from rest_framework import serializers
from .models import Teacher, Student, Course, Enrollment

# Converts Teacher objects to/from JSON
class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'  # Include all fields from the model

# Converts Student objects to/from JSON
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

# Converts Course objects to/from JSON
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

# Converts Enrollment objects to/from JSON
class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'