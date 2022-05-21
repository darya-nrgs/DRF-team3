from django.urls import path, include

from .views import roadmap ,steps
from rest_framework import routers

app_name = "roadmap"



router = routers.SimpleRouter()
router.register('roadmap',roadmap, basename = "roadmap"),
router.register('steps',steps, basename = "steps"),

urlpatterns = [
    path("", include(router.urls)),

]
