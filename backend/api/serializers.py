from rest_framework import serializers
from django.contrib.auth import get_user_model
from teachers.models import Teacher
from students.models import Student


class SignUpSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    role = serializers.ChoiceField(choices=[('teacher', 'Teacher'), ('student', 'Student')])

    phoneno = serializers.CharField(max_length=15, required=False, allow_blank=True)
    address = serializers.CharField(max_length=255, required=False, allow_blank=True)
    profilepic = serializers.ImageField(required=False, allow_null=True)

    def create(self, validated_data):
        role = validated_data.pop("role")
        password = validated_data.pop("password")
        phoneno = validated_data.pop("phoneno", "")
        address = validated_data.pop("address", "")
        profilepic = validated_data.pop("profilepic", None)

        User = get_user_model()
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=password,
            role=role   # ✅ save role in CustomUser
        )

        if role == "teacher":
            Teacher.objects.create(
                user=user,
                phoneno=phoneno,
                address=address,
                profilepic=profilepic
            )
        elif role == "student":
            Student.objects.create(
                user=user,
                enrollment="",   # can be updated later
                phoneno=phoneno,
                address=address,
                profilepic=profilepic
            )

        return user
