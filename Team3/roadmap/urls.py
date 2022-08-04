from posixpath import basename
from django.urls import path, include

from .views import RoadmapViews ,HashtagViews,StepsViews ,LikesViews,CommentViews
from rest_framework import routers

app_name = "roadmap"

router = routers.SimpleRouter()
router.register('steps', StepsViews,basename = "steps")
router.register('comments', CommentViews,basename = "comments")
router.register('hashtags', HashtagViews,basename = "hashtags")
router.register('r', RoadmapViews,basename = "roadmap")

urlpatterns = [
    # <int:pk>/
    path("likes/",LikesViews.as_view() ,name='like'),
    path("", include(router.urls)),
]
