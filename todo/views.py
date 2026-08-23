from django.shortcuts import render, redirect
from django.http import HttpResponse, Http404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from todo import models
from todo.models import TODOO


def home(request):
    """Redirect to todo page if logged in, otherwise to login."""
    if request.user.is_authenticated:
        return redirect('todopage')
    return redirect('loginn')


def signup(request):
    if request.method == 'POST':
        fnm = request.POST.get('fnm', '').strip()
        emailid = request.POST.get('emailid', '').strip()
        pwd = request.POST.get('pwd', '')

        # Validation
        if not fnm or not emailid or not pwd:
            messages.error(request, 'All fields are required.')
            return render(request, 'signup.html')

        if len(pwd) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
            return render(request, 'signup.html')

        # Check if username already exists
        if User.objects.filter(username=fnm).exists():
            messages.error(request, 'Username already taken. Please choose another.')
            return render(request, 'signup.html')

        # Check if email already exists
        if User.objects.filter(email=emailid).exists():
            messages.error(request, 'Email already registered. Please login instead.')
            return render(request, 'signup.html')

        try:
            my_user = User.objects.create_user(
                username=fnm,
                email=emailid,
                password=pwd
            )
            my_user.save()
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('loginn')
        except Exception:
            messages.error(request, 'Something went wrong. Please try again.')
            return render(request, 'signup.html')

    return render(request, 'signup.html')


def loginn(request):
    # If already logged in, go to todo page
    if request.user.is_authenticated:
        return redirect('todopage')

    if request.method == 'POST':
        fnm = request.POST.get('fnm', '').strip()
        pwd = request.POST.get('pwd', '')

        if not fnm or not pwd:
            messages.error(request, 'Please enter both username and password.')
            return render(request, 'loginn.html')

        userr = authenticate(request, username=fnm, password=pwd)
        if userr is not None:
            login(request, userr)
            return redirect('todopage')
        else:
            messages.error(request, 'Invalid username or password.')
            return render(request, 'loginn.html')

    return render(request, 'loginn.html')


@login_required(login_url='/loginn/')
def todo(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            obj = models.TODOO(title=title, user=request.user)
            obj.save()
            messages.success(request, 'Task added!')
        else:
            messages.error(request, 'Task title cannot be empty.')
        return redirect('todopage')

    res = models.TODOO.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo.html', {'res': res})


@login_required(login_url='/loginn/')
def delete_todo(request, srno):
    """Delete a todo — only if it belongs to the logged-in user."""
    try:
        obj = models.TODOO.objects.get(srno=srno, user=request.user)
        obj.delete()
        messages.success(request, 'Task deleted.')
    except models.TODOO.DoesNotExist:
        messages.error(request, 'Task not found.')
    return redirect('todopage')


@login_required(login_url='/loginn/')
def edit_todo(request, srno):
    """Edit a todo — only if it belongs to the logged-in user."""
    try:
        obj = models.TODOO.objects.get(srno=srno, user=request.user)
    except models.TODOO.DoesNotExist:
        messages.error(request, 'Task not found.')
        return redirect('todopage')

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            obj.title = title
            obj.save()
            messages.success(request, 'Task updated!')
        else:
            messages.error(request, 'Task title cannot be empty.')
            return render(request, 'edit_todo.html', {'obj': obj})
        return redirect('todopage')

    return render(request, 'edit_todo.html', {'obj': obj})


@login_required(login_url='/loginn/')
def signout(request):
    logout(request)
    messages.success(request, 'You have been signed out.')
    return redirect('loginn')
