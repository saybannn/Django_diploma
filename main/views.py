from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def lecture(request):
    return render(request, 'lecture.html')

def presentation(request):
    return render(request, 'presentation.html')

def implementations(request):
    return render(request, 'implementations.html')
