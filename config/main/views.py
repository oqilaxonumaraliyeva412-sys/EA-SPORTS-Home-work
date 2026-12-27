from django.shortcuts import render, redirect
from .models import Students
from django.http import HttpResponse

def home(request):
    students = Students.objects.all()

    return render(request, 'home.html', {
        'students': students
    })

def create(request):
    if request.method == 'POST':
        Students.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            course=request.POST.get('course'),
        )
        return redirect('home')

    return render(request, 'create.html')
