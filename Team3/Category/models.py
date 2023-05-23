from django.db import models
from safedelete.models import SafeDeleteModel
from safedelete.models import SOFT_DELETE,UniqueConstraint
from django.db.models import Q


class category(models.Model):
    class Meta:
        verbose_name= "دسته بندی"
        verbose_name_plural= "دسته بندی ها"
    title=models.CharField(max_length=60, unique=True )
    thumbnail = models.ImageField(upload_to="images/",verbose_name="تصویر بند انگشتی")
    
    
    
    def __str__(self):
        return self.title
      
    def get_image(self):
        return "/media/"+str(self.thumbnail)
