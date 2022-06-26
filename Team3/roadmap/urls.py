from django.urls import path, include

from .views import RoadmapViews ,StepsViews ,LikesViews,CommentViews
from rest_framework import routers

app_name = "roadmap"



router = routers.SimpleRouter()
router.register('',RoadmapViews, basename = "roadmap"),
router.register('steps',StepsViews, basename = "steps"),
Comment_router = routers.SimpleRouter()

Comment_router.register('Comment',CommentViews, basename = "Comment"),

urlpatterns = [
    path("likes/",LikesViews.as_view() ,name='like'),
    path("", include(router.urls)),
    path("Comment/", include(Comment_router.urls)),

]
