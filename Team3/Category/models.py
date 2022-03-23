from tabnanny import verbose
# from turtle import title
from django.db import models


class category(models.Model):
    class Meta:
        verbose_name= "دسته بندی"
        verbose_name_plural= "دسته بندی ها"
    title=models.CharField(max_length=60, unique=True )
    
    
    def __str__(self):
        return self.title
    
    

    
    
    
    

