from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def devices(request):
    return HttpResponse("Devices Page")

def logs(request):
    return HttpResponse("Logs Page")