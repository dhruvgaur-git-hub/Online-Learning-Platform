from django.db import models
from django.contrib.auth.models import AbstractUser
class CustomUser(AbstractUser):
    ROLE=(('student', 'Student'),('instructor', 'Instructor'))
    role=models.CharField(max_length=10, choices=ROLE)
    