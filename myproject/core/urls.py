from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = 'home'),
    path('about/',views.about, name='about'),
    path('contact/',views.contact,name='contact'),
    path('profile/', views.profile,name='profile'),
    path('hello/', views.hello, name ='hello' ),
    path('bikes/', views.bike_list, name = 'bikes_list'),


]
