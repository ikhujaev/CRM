from django.urls import path
from .views import *

urlpatterns = [
    path('',teachers_list,name='teachers_list'),
    path('group/',groups_list,name='groups_list'),
    path('edit_teacher/<int:pk>/',edit_teacher,name='edit_teacher'),
    path('add_teacher/',add_teacher,name='add_teacher'),
    path('add_group/',add_group,name='add_group'),
    path('edit_group.css/<int:pk>/', edit_group,name='edit_group'),
    path('delete_group/<int:pk>/', delete_group,name='delete_group'),
    path('delete_teacher/<int:pk>/', delete_teacher,name='delete_teacher'),
    path('teacher_detail/<int:pk>/', teacher_detail,name='teacher_detail'),
    path('group_detail/<int:pk>/', group_detail,name='group_detail'),
]
