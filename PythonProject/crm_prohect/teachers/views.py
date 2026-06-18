from django.shortcuts import render, redirect, get_object_or_404
from .forms import *
from .models import *


def teachers_list(request):
    teachers=Teachers.objects.all()
    return render(request,'teachers/teachers_list.html',{'teachers':teachers})

def groups_list(request):
    teacher=get_object_or_404(Teachers)
    groups1=teacher.groups.all()
    return render(request,'group_list.html',{'groups1':groups1 , 'teacher':teacher})

def add_teacher(request):
    if request.method=='POST':
        form=TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teachers_list')
    else:
        form=TeacherForm()
        return render(request,'teachers/add_teacher1.html',{'form':form})

def add_group(request):
    if request.method=='POST':
        form=GroupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('groups_list')
    else:
        form=GroupForm()
        return render(request,'group/add_group.html',{'form':form})

def edit_teacher(request,pk):
    teacher2=Teachers.objects.get(pk=pk)
    if request.method=='POST':
        form=TeacherForm(request.POST,instance=teacher2)
        if form.is_valid():
            form.save()
            return redirect('teachers_list')
    else:
        form=TeacherForm(instance=teacher2)
        return render(request,'teachers/edit_teacher.html',{'form':form})

def edit_group(request,pk):
    group2=Groups.objects.get(pk=pk)
    if request.method=='POST':
        form=GroupForm(request.POST,instance=group2)
        if form.is_valid():
            form.save()
            return redirect('groups_list')
    else:
        form=GroupForm(instance=group2)
        return render(request,'group/edit_group.html',{'form':form})

def teacher_detail(request,pk):
    teacher1=Teachers.objects.get(pk=pk)
    groups2=teacher1.groups.all()
    print( groups2)
    return render(request,'teachers/teacher_detail.html',{'teacher1':teacher1,'groups2':groups2})
    print(teacher1,)
def group_detail(request,pk):
    group1=Groups.objects.get(pk=pk)
    return render(request,'group/group_detail.html',{'group1':group1})

def delete_teacher(request,pk):
    teacher2=Teachers.objects.filter(pk=pk).delete()
    return redirect('teachers_list')

def delete_group(request,pk):
    group2=Groups.objects.filter(pk=pk).delete()
    return redirect('groups_list')

