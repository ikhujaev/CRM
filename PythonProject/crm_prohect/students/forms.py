from django import forms
from .models import *

class StudentForm(forms.ModelForm):
    class Meta:
        model=Students
        fields="__all__"