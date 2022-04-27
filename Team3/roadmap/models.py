from pyexpat import model
from xmlrpc.client import boolean
from django.db import models
from django.utils import timezone
from UserModel.models import Users
from Team3 import settings
# Create your models here.
class Hashtag(models.Model):
    class Meta:
        verbose_name='برچسب'
        verbose_name_plural= "برچسب ها"
        
    title=models.CharField(max_length=60 , unique=True )
    
    
class roadmapmodel(models.Model):
    title = models.CharField(max_length=50)
    created_at = models.DateTimeField(default=timezone.now)
    date_modified = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False)
    description = models.TextField(max_length=500)
    author = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True)
    thumbnail = models.ImageField(upload_to="images/")
    
    
    
    def __str__(self):
        return self.title
    def get_image(self):
        return "/media/roadmap"+str(self.thumbnail)

class Steps(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=500)
    # p_id = models.ForeignKey(on_delete=models.ManyToManyField())
    p_id = models.ForeignKey('self',on_delete=models.PROTECT,related_name='+',null=True,blank=True)
    

