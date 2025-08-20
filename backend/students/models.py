from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.conf import settings

# Create your models here.



class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student_profile")
    enrollment = models.CharField(max_length=20)
    phoneno = models.CharField(max_length=15)
    address = models.TextField(null=True, blank=True)
    profilepic = models.ImageField(upload_to="profile_pics/")
    joined_on = models.DateField(auto_now_add=True)
    

    def __str__(self):
        return self.user.username


