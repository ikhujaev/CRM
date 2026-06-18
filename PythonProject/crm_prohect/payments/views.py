from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from students.models import Students
from teachers.models import Groups


def add_payment(request, student_id):
    student = get_object_or_404(Students, id=student_id)
    subjects = Groups.objects.all()
    print(subjects)

    if request.method == 'POST':
        subject_id = request.POST.get('subject')
        amount = request.POST.get('amount')

        Payment.objects.create(
            student=student,
            subject_id=subject_id,
            amount=amount
        )
        return redirect('payment_list', student_id=student.id)

    return render(request, 'payment/payment.html', {
        'student': student,
        'subjects': subjects
    })

def payments_list(request,student_id):
    student=get_object_or_404(Students,id=student_id)
    payments=student.payments.all()
    print(payments[0])
    return render(request,'payments_list.html',{'student':student,'payments':payments})

def delete_payment(request,payment_id):
    payment=get_object_or_404(Payment,id=payment_id)
    student_id=payment.student.id
    payment.delete()
    return redirect('payment_list',student_id=student_id)