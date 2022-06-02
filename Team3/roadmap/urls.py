from django.urls import path, include

from .views import RoadmapViews ,StepsViews ,LikesViews
from rest_framework import routers

app_name = "roadmap"



router = routers.SimpleRouter()
router.register('',RoadmapViews, basename = "roadmap"),
router.register('steps',StepsViews, basename = "steps"),
# router.register('likes',LikesViews, basename = "likes"),

urlpatterns = [
    path("", include(router.urls)),
]
urlpatterns = [
    path("likes/",LikesViews.as_view() ,name='like'),
]
