
from django.urls import path, include
from teachers.views import TeachersView, TeachersDetailView
from students.views import StudentsView, StudentsDetailView


urlpatterns =[

    path('teacher/', TeachersView.as_view()),
    path('teacher/<int:pk>/', TeachersDetailView.as_view()),
    path('student/', StudentsView.as_view()),
    path('student/<int:pk>', StudentsDetailView.as_view()),
]
