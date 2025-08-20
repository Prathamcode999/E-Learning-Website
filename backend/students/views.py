from django.shortcuts import render
from .models import Student
from .serializers import studentSerializer
from rest_framework import generics


# Create your views here.
class StudentsView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer

class StudentsDetailView(generics.RetrieveDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = studentSerializer
    lookup_field = 'pk'