from django.db import models
from django.contrib.auth.models import User

class Registration(models.Model):
    SPORT_CHOICES = [
        ('cricket', 'Cricket'),
        ('football', 'Football'),
        ('badminton', 'Badminton'),
        ('athletics', 'Athletics (100m/200m)'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    student_name = models.CharField(max_length=100)  # Fixed: removed max_index=False
    department = models.CharField(max_length=50)
    sport = models.CharField(max_length=20, choices=SPORT_CHOICES)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.sport}"