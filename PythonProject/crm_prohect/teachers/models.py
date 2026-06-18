from django.db import models

class Teachers(models.Model):
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=20)
    salary = models.IntegerField(default=50)

    def __str__(self):
        return self.name


class Groups(models.Model):
    g_name = models.CharField(max_length=100)
    teachers = models.ManyToManyField(Teachers,related_name='groups')
    g_payment=models.IntegerField(default=0)
    subject=models.CharField(max_length=100)
    starting_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)
    students_amount=models.IntegerField(default=0)
    def __str__(self):
        return self.g_name