from django.db import models
from students.models import Students
from teachers.models import Groups

class Payment(models.Model):
    student = models.ForeignKey(Students, on_delete=models.CASCADE,related_name='payments')
    subject = models.ForeignKey(Groups, on_delete=models.CASCADE)
    amount=models.PositiveIntegerField()
    fee_day=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.student}-{self.amount}"
