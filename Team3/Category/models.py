from django.db import models

class category(models.Model):
    class Meta:
        verbose_name= "دسته بندی"
        verbose_name_plural= "دسته بندی ها"
    title=models.CharField(max_length=60 )
    head_id=models.IntegerField(default=False)
    
    
    def __str__(self):
        return self.title

