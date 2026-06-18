from django.urls import path
from .views import *

urlpatterns = [
    path('students_list/',students_list,name='students_list'),
    path('add_student/',add_student,name='add_student'),
    path('student_detail/<int:pk>/', student_detail,name='student_detail'),
    path('edit/<int:pk>/', edit_student,name='edit'),
    path('delete_student/<int:pk>/', delete_student,name='delete_student'),
]