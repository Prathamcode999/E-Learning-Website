from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.conf import settings

# Create your models here.

class Teacher(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="teachers_profile")
    phoneno = models.CharField(max_length=15)
    address = models.TextField(null=True, blank=True)
    profilepic = models.ImageField(upload_to="profile_pics/")
    joined_on = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.user.username

class Course(models.Model):
    course = models.CharField(max_length=100, unique=True)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    teacher = models.ForeignKey(Teacher,on_delete=models.SET_NULL,null=True,blank=True, related_name='courses')

    def __str__(self):
        return self.course
    