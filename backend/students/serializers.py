from rest_framework import serializers
from .models import Student

class studentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    class Meta:
        model = Student
        fields = "__all__"