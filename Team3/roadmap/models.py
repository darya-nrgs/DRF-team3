from django.db import models
from django.utils import timezone
from UserModel.models import Users
from Team3 import settings
from Category.models import category
from safedelete.models import SafeDeleteModel
from safedelete.models import SOFT_DELETE,UniqueConstraint,SOFT_DELETE_CASCADE
from django.db.models import Q

# Create your models here.

class HashtagModels(models.Model):
    class Meta:
        verbose_name='برچسب'
        verbose_name_plural= "برچسب ها"
        
    title=models.CharField(max_length=60 , unique=True )
    
    def __str__(self):
        return self.title


class RoadmapModels(SafeDeleteModel):
    _safedelete_policy = SOFT_DELETE_CASCADE
    title = models.CharField(max_length=50)
    created_at = models.DateTimeField(default=timezone.now)
    date_modified = models.DateTimeField(auto_now=True)
    description = models.TextField(max_length=500)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,null=True,on_delete=models.SET_NULL)
    thumbnail = models.ImageField(upload_to="images/" , null=True)
    category = models.ForeignKey(category,null=True, blank=True, on_delete=models.SET_NULL , related_name='category')
    hashtag = models.ForeignKey(HashtagModels,null=True, blank=True, on_delete=models.SET_NULL , related_name='hashtag')
    
    def total_likes(self):
        return self.likes.count()
    
    
    def __str__(self):
        return str(self.id)
    def get_image(self):
        return "/media/roadmap"+str(self.thumbnail)

class StepsModels(models.Model):
    # owner = models.ForeignKey(Users ,on_delete = models.CASCADE,related_name='steps',blank=True)
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=500)
    p_id = models.ForeignKey('self',on_delete=models.PROTECT,related_name='+',null=True,blank=True)
    roadmap=models.ForeignKey(RoadmapModels , on_delete=models.CASCADE)  


class Comment(models.Model):
    owner = models.ForeignKey(Users ,on_delete = models.CASCADE,related_name='comments')
    roadmap = models.ForeignKey(RoadmapModels ,on_delete = models.CASCADE ,related_name='comments')
    content = models.TextField()
    p_date = models.DateTimeField(editable=False ,null = True)
    u_date = models.DateTimeField(null = True)
    active = models.BooleanField(default=False)
    email = models.EmailField()

    def save(self, *args, **kwargs):
        if not self.id:
            self.p_date = timezone.now()
        self.u_date = timezone.now()
        return super(Comment, self).save(*args, **kwargs)


class Like(models.Model):
    owner = models.ForeignKey(Users ,on_delete = models.CASCADE,related_name='likes',blank=True)
    roadmap = models.ForeignKey( RoadmapModels ,on_delete = models.CASCADE ,related_name='likes' )
    like = models.BooleanField()

    
