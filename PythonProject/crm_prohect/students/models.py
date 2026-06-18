from django.db import models
from teachers.models import Groups
class Students(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    degree = models.CharField(max_length=100)
    def __str__(self):
        return self.first_name
