# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("This is home page")
# def about(request):
#     return HttpResponse("This is about page ")
# def contact(request):
#     return HttpResponse("This is contact page")

from django.shortcuts import render
def home(request):
    context = {
        'username' : 'Guy',
        'students' : ['Ram','sita','laxman']


    }
    return render(request,'home.html',context)
def about(request):
    context = {
        'page_name' : 'About page',
        'info': 'This page is about our Django learning journey'
    }
    return render(request,'about.html',context)
def contact(request):
    context = {
        
        'user_name':'guy',
        'Email':'username123@gmai.com',
        'Contact_no':'12345'
    }
    return render(request,'contact.html',context)
# TASK:
# 1. In views.py create a new page: profile
# 2. Send username, email, and city using context
# 3. Display them in profile.html using {{ }}
# 4. Add URL: /profile/
def profile(request):
    context = {
        'username' : 'Guy',
        'Email' : 'username123@gmail.com',
        'city' : 'Newyork'
    }
    return render(request,'profile.html',context)
from django.http import HttpResponse
def hello(request):
    return HttpResponse("Hello django")
from django.shortcuts import render
from .models import Bike
def bike_list(request):
    bikes = Bike.objects.all()
    return render(request,'core/bike_list.html',{'bikes':bikes})