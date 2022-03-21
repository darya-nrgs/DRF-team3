from django.db import models

# Create your models here.
class Hashtag(models.Model):
    class Meta:
        verbose_name='برچسب'
        verbose_name_plural= "برچسب ها"
        
    title=models.CharField(max_length=60 , unique=True )