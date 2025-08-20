from django.shortcuts import render
from rest_framework import generics
from .serializers import SignUpSerializer
from rest_framework.permissions import AllowAny
from .models import CustomUser

# Create your views here.

class SignupView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = SignUpSerializer
    permission_classes = [AllowAny]