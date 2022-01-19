from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Sign_Up_Model(models.Model):
    user = models.CharField(max_length=20)
    email = models.EmailField(max_length=50)
    password = models.CharField(max_length=20)
    fname  = models.CharField(max_length=20)
    lname = models.CharField(max_length=20)

    def __str__(self):
        return self.user
    def set_password(self,passw):
        self.password = passw