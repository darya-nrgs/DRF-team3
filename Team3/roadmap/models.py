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
    # نباید نشون داده بشه is deleted
    description = models.TextField(max_length=500)
    author = models.ForeignKey(settings.AUTH_USER_MODEL,null=True,on_delete=models.SET_NULL)
    thumbnail = models.ImageField(upload_to="images/" , null=True)
    category = models.ForeignKey(category,null=True, blank=True, on_delete=models.SET_NULL , related_name='category')
    hashtag = models.ForeignKey(HashtagModels,null=True, blank=True, on_delete=models.SET_NULL , related_name='hashtag')

    
    
    def __str__(self):
        return str(self.id)
    def get_image(self):
        return "/media/roadmap"+str(self.thumbnail)

class StepsModels(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=500)
    p_id = models.ForeignKey('self',on_delete=models.PROTECT,related_name='+',null=True,blank=True)
    roadmap=models.ForeignKey(RoadmapModels , on_delete=models.CASCADE)  



class LikeModels(models.Model):
    class Meta:
        unique_together = ('user', 'roadmap')
    like= models.BooleanField(default=False)
    roadmap=models.ForeignKey(RoadmapModels, on_delete=models.CASCADE , related_name="Likes" , blank=True)
    user = models.ForeignKey(Users,on_delete=models.CASCADE , blank=True)

    
    
    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        like_dislike = int(self.state)
        return ['Dislike', 'Like'][like_dislike]


    
class CommentModel(models.Model):
    roadmap = models.ForeignKey(RoadmapModels,on_delete=models.CASCADE,related_name='comments')
    name = models.ForeignKey(Users,on_delete=models.CASCADE , blank=True)
    email = models.EmailField()
    body = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_on']
    
    
    





    