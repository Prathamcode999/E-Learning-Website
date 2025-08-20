from django.shortcuts import render
from rest_framework import generics
from .serializers import teacherSerialier
from .models import Teacher

# Create your views here.
class TeachersView(generics.ListCreateAPIView):
    queryset = Teacher.objects.all()
    serializer_class = teacherSerialier

class TeachersDetailView(generics.RetrieveDestroyAPIView):
    queryset= Teacher.objects.all()
    serializer_class = teacherSerialier
    lookup_field = 'pk'