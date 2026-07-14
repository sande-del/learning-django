from django.db import models

# Create your models here.
class Profile(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(null=True, blank=True)
    address = models.TextField(max_length=200, null=True, blank=True)
    image = models.ImageField(upload_to="images/", null=True, blank=True)
    file = models.FileField(upload_to="files/", null=True, blank=True)
    
class car(models.Model):
    name = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    speed = models.IntegerField(default=100)
class Bike(models.Model):
    name = models.CharField(max_length=20)
    model = models.CharField(max_length=50)
    speed = models.IntegerField()
class hello(models.Model):
    print("this is hello django")

