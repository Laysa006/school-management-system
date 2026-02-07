from rest_framework import generics
from .models import Teacher, Student, Course, Enrollment
from .serializers import TeacherSerializer, StudentSerializer, CourseSerializer, EnrollmentSerializer

# TEACHER VIEWS
class TeacherListCreateView(generics.ListCreateAPIView):
    """
    GET: Returns list of all teachers
    POST: Creates a new teacher
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class TeacherDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Returns one teacher by ID
    PUT/PATCH: Updates a teacher
    DELETE: Deletes a teacher
    """
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

# STUDENT VIEWS
class StudentListCreateView(generics.ListCreateAPIView):
    """
    GET: Returns list of all students
    POST: Creates a new student
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Returns one student by ID
    PUT/PATCH: Updates a student
    DELETE: Deletes a student
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

# COURSE VIEWS
class CourseListCreateView(generics.ListCreateAPIView):
    """
    GET: Returns list of all courses
    POST: Creates a new course
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Returns one course by ID
    PUT/PATCH: Updates a course
    DELETE: Deletes a course
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

# ENROLLMENT VIEWS
class EnrollmentListCreateView(generics.ListCreateAPIView):
    """
    GET: Returns list of all enrollments
    POST: Creates a new enrollment
    """
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer

class EnrollmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Returns one enrollment by ID
    PUT/PATCH: Updates an enrollment
    DELETE: Deletes an enrollment
    """
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer