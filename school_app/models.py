from django.db import models

# TEACHER MODEL - Stores teacher information
class Teacher(models.Model):
    teacher_id = models.AutoField(primary_key=True)  # Auto-incrementing ID
    first_name = models.CharField(max_length=100)    # Teacher's first name
    last_name = models.CharField(max_length=100)     # Teacher's last name
    email = models.EmailField(unique=True)           # Email (must be unique)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"  # How teacher appears in admin

# STUDENT MODEL - Stores student information
class Student(models.Model):
    student_id = models.AutoField(primary_key=True)  # Auto-incrementing ID
    first_name = models.CharField(max_length=100)    # Student's first name
    last_name = models.CharField(max_length=100)     # Student's last name
    email = models.EmailField(unique=True)           # Email (must be unique)
    phone_number = models.CharField(max_length=15)   # Phone number
    date_of_birth = models.DateField()               # Birthday
    enrollment_date = models.DateField(auto_now_add=True)  # Auto-set when created
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

# COURSE MODEL - Stores course information
class Course(models.Model):
    course_id = models.AutoField(primary_key=True)    # Auto-incrementing ID
    course_code = models.CharField(max_length=20, unique=True)  # e.g., "CS101"
    course_name = models.CharField(max_length=200)    # e.g., "Intro to Python"
    description = models.TextField()                  # Course description
    credits = models.IntegerField()                   # Number of credits
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='courses')  # Link to teacher
    semester = models.CharField(max_length=20)        # e.g., "Fall 2024"
    max_enrollment = models.IntegerField()            # Max number of students
    
    def __str__(self):
        return f"{self.course_code} - {self.course_name}"

# ENROLLMENT MODEL - Links students to courses
class Enrollment(models.Model):
    ENROLLMENT_STATUS = [
        ('enrolled', 'Enrolled'),    # Currently taking the course
        ('completed', 'Completed'),  # Finished the course
        ('dropped', 'Dropped'),      # Dropped the course
    ]
    
    enrollment_id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')  # Link to student
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')    # Link to course
    status = models.CharField(max_length=20, choices=ENROLLMENT_STATUS, default='enrolled')
    enrollment_date = models.DateField(auto_now_add=True)  # When enrolled
    completion_date = models.DateField(null=True, blank=True)  # When completed (optional)
    
    class Meta:
        unique_together = ['student', 'course']  # A student can't enroll in same course twice
    
    def __str__(self):
        return f"{self.student} enrolled in {self.course}"