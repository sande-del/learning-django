from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def notes_home(request):
    return HttpResponse("Notes is connected")