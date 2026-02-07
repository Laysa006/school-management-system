from django.urls import path
from . import views

urlpatterns = [
    # TEACHER URLs
    path('teachers/', views.TeacherListCreateView.as_view(), name='teacher-list'),
    # Example: GET http://localhost:8000/api/teachers/
    
    path('teachers/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher-detail'),
    # Example: GET http://localhost:8000/api/teachers/1/
    
    # STUDENT URLs
    path('students/', views.StudentListCreateView.as_view(), name='student-list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    
    # COURSE URLs
    path('courses/', views.CourseListCreateView.as_view(), name='course-list'),
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),
    
    # ENROLLMENT URLs
    path('enrollments/', views.EnrollmentListCreateView.as_view(), name='enrollment-list'),
    path('enrollments/<int:pk>/', views.EnrollmentDetailView.as_view(), name='enrollment-detail'),
]