from django.db import models
from safedelete.models import SafeDeleteModel
from safedelete.models import SOFT_DELETE,UniqueConstraint
from django.db.models import Q


class category(models.Model):
    class Meta:
        verbose_name= "دسته بندی"
        verbose_name_plural= "دسته بندی ها"
    title=models.CharField(max_length=60, unique=True )
    
    
    def __str__(self):
        return self.title

# class Question(models.Model):
#     question_text = models.CharField(max_length=200)
#     pub_date = models.DateTimeField('date published', null=True)
#     author = models.CharField(max_length=200, null=True)

#     def __str__(self):
#         return self.question_text

# class Choice(models.Model):
#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     choice_text = models.CharField(max_length=200)
#     votes = models.IntegerField(default=0)

#     def __str__(self):
#         return self.choice_text
    
    

    
    
    
    

