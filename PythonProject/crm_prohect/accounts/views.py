from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from .forms import UserRegForm, LoginForm
from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    return render(request, 'base.html')

def register(request):
    if request.method == "POST":
        form = UserRegForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f"Account create for {username}")
            return redirect("login")
    else:
        form = UserRegForm()
    return render(request, 'account/register.html', {'form':form})

def user_login(request):
    if request.method=="POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username=form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user= authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "You are now logged in")
                return redirect('index')
            else:
                messages.error(request, "Invalid username or password")
    else:
        form = LoginForm()
    return render(request, 'account/login.html', {'form':form})

def logout_view(request):
    return redirect('login')
    return render(request, 'logout.html')

