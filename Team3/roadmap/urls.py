from posixpath import basename
from django.urls import path, include

from .views import RoadmapViews ,HashtagViews,StepsViews ,CommentViewSet,LikeViewSet
from rest_framework import routers

app_name = "roadmap"

router = routers.SimpleRouter()
router.register('steps', StepsViews,basename = "steps")
router.register('hashtags', HashtagViews,basename = "hashtags")
router.register('r', RoadmapViews,basename = "roadmap")
router.register('likes' ,LikeViewSet ,basename='likes')
router.register('comments',CommentViewSet,basename = "comments")

urlpatterns = [
    path("", include(router.urls)),
]
