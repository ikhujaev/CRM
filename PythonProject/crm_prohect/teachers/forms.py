from django import forms
from .models import *

class TeacherForm(forms.ModelForm):
    class Meta:
        model=Teachers
        fields='__all__'

class GroupForm(forms.ModelForm):
    class Meta:
        model=Groups
        fields='__all__'