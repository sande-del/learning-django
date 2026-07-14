from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Profile
from .models import car
from .models import Bike
from .models import hello

admin.site.register(Profile)
admin.site.register(car)
admin.site.register(Bike)
admin.site.register(hello)
