from django.shortcuts import render
from .models import *

def schedule(request):
    schedules = Schedule.objects.all()
    return render(request, 'base.html', {'schedules': schedules})