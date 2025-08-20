from rest_framework import serializers
from .models import Teacher

class teacherSerialier(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    class Meta:
        model = Teacher
        fields = "__all__"