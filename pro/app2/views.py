from django.shortcuts import render
from django.http import HttpResponse


def third(request):
    return render(request,'third.html')

def fourth(request):
    return render(request,'fourth.html')