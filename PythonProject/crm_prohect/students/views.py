from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render,get_object_or_404,redirect
from .models import *
from .forms import *

def students_list(request):
    q = request.GET.get('q', '')  # qidiruv so'zi

    students = Students.objects.all()

    if q:
        students = students.filter(
            Q(first_name__icontains=q) |
            Q(last_name__icontains=q)
        )

    paginator = Paginator(students, 5)  # har sahifada 5 ta
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'q': q,
    }

    return render(request, 'student/students.html', context)
def edit_student(request, pk):
    student=get_object_or_404(Students,pk=pk)
    if request.method=='POST':
        form=StudentForm(request.POST,instance=student)
        if form.is_valid():
            form.save()
            return redirect('students_list')
    else:
        form=StudentForm(instance=student)
    return render(request,'student/edit_student.html',{'form':form})

def delete_student(request, pk):
    Students.objects.filter(pk=pk).delete()
    return redirect('students_list')


def student_detail(request,pk):
    student=get_object_or_404(Students,pk=pk)
    return render(request,'student/student_detail.html',{'student':student})


def add_student(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('students_list')
    else:
        form=StudentForm()
        return render(request,'student/add_student.html',{'form':form})
