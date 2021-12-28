from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

# Create your models here.
class T_Sing_up_Model(models.Model):
    user = models.CharField(max_length=20)
    email = models.EmailField(max_length=50)
    phoneNumber = PhoneNumberField(unique = True, null = False, blank = False)
    password = models.CharField(max_length=20)
    fname  = models.CharField(max_length=20)
    lname = models.CharField(max_length=20)
    
    
class S_Sing_up_Model(models.Model):
    user = models.CharField(max_length=20)
    email = models.EmailField(max_length=50)
    password = models.CharField(max_length=20)
    fname  = models.CharField(max_length=20)
    lname = models.CharField(max_length=20)