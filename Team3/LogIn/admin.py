from django.contrib import admin
from .models import MyUserManager , Users

# Register your models here.


admin.site.register(Users,MyUserManager)

