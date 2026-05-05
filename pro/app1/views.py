from django.shortcuts import render
from django.http import HttpResponse
#function based views

#class based view

# def home(request):
#     return HttpResponse("Welcome to Django")
#
# def index(request):
#     return HttpResponse("This is Index")

def home(request):
    return render(request,'home.html')

def first(request):
    return render(request,'first.html')

def second(request):
    return render(request,'second.html')


