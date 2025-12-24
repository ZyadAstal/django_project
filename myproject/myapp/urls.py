from django.urls import path
from . import views

urlpatterns = [
    path('student-info/', views.show_student_info, name='student_info'),
]
