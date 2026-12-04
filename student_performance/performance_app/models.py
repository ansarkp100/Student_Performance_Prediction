from django.db import models
from django.contrib.auth.models import User
import uuid


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Administrator'),
        ('instructor', 'Instructor'),
        ('student', 'Student'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    institution = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_full_name(self):
        """Return the full name of the user"""
        if self.full_name:
            return self.full_name
        return self.user.get_full_name() or self.user.username
    
    def __str__(self):
        return f"{self.user.username} ({self.role})"


class Course(models.Model):
    course_id = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=200)
    instructor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='courses')
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.course_id} - {self.course_name}"


class Student(models.Model):
    PERFORMANCE_CHOICES = [
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('average', 'Average'),
        ('poor', 'Poor'),
        ('at_risk', 'At Risk'),
    ]

    student_id = models.CharField(max_length=20, unique=True)
    # FIXED: Made user_account nullable
    user_account = models.OneToOneField(
        User, on_delete=models.CASCADE, null=True, blank=True, related_name='student_account'
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()

    course = models.ForeignKey(
        Course, on_delete=models.SET_NULL, null=True, blank=True
    )

    attendance = models.FloatField(default=100.0)
    assignment_score = models.FloatField(default=0.0)
    quiz_score = models.FloatField(default=0.0)
    time_spent = models.FloatField(default=0.0)
    forum_posts = models.IntegerField(default=0)
    resources_viewed = models.IntegerField(default=0)

    predicted_performance = models.CharField(
        max_length=20, choices=PERFORMANCE_CHOICES, blank=True
    )
    actual_performance = models.CharField(
        max_length=20, choices=PERFORMANCE_CHOICES, blank=True
    )

    is_at_risk = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 

    def __str__(self):
        return self.student_id


class UploadedFile(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True, blank=True)
    file = models.FileField(upload_to='uploads/csv/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)
    rows_processed = models.IntegerField(default=0)


class PredictionModel(models.Model):
    name = models.CharField(max_length=100)
    algorithm = models.CharField(max_length=50)
    accuracy = models.FloatField(null=True, blank=True)
    precision = models.FloatField(null=True, blank=True)
    recall = models.FloatField(null=True, blank=True)
    model_file = models.FileField(upload_to='models/', null=True, blank=True)
    features = models.JSONField(default=list)
    trained_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=False)

class Instructor(models.Model):
    instructor_id = models.CharField(max_length=20, unique=True)
    user_account = models.OneToOneField(
        User, on_delete=models.CASCADE, null=True, blank=True, related_name='instructor_account'
    )
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    institution = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.instructor_id} - {self.first_name} {self.last_name}"

class ImprovementSuggestion(models.Model):
    """Store improvement suggestions for students"""
    PRIORITY_CHOICES = [
        ('high', 'High Priority'),
        ('medium', 'Medium Priority'),
        ('low', 'Low Priority'),
    ]
    
    CATEGORY_CHOICES = [
        ('attendance', 'Attendance'),
        ('quiz', 'Quiz Performance'),
        ('assignment', 'Assignments'),
        ('time', 'Time Management'),
        ('participation', 'Participation'),
        ('general', 'General'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='suggestions')
    instructor = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='general')
    suggestion = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    action_items = models.JSONField(default=list)  # List of specific action steps
    resources = models.JSONField(default=list)  # Links to resources, videos, etc.
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def get_category_display(self):
        """Get display name for category"""
        for code, name in self.CATEGORY_CHOICES:
            if code == self.category:
                return name
        return self.category
    
    def get_priority_display(self):
        """Get display name for priority"""
        for code, name in self.PRIORITY_CHOICES:
            if code == self.priority:
                return name
        return self.priority
    
    def __str__(self):
        return f"Suggestion for {self.student.student_id} - {self.get_category_display()}"


class StudentNote(models.Model):
    """Private notes from instructor about student"""
    student = models.ForeignKey(
        Student, 
        on_delete=models.CASCADE, 
        related_name='instructor_notes'
    )
    instructor = models.ForeignKey(User, on_delete=models.CASCADE)
    note = models.TextField()
    is_private = models.BooleanField(default=True)  # If False, student can see
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Note for {self.student.student_id} by {self.instructor.username}"