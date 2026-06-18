from django.db import models
from teachers.models import Groups

class Schedule(models.Model):
    groups = models.ForeignKey(Groups, on_delete=models.CASCADE)
    days = models.TextField(max_length=100)
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return self.days
