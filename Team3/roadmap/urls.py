from django.urls import path, include
from .views import roadmap 
from rest_framework import routers

app_name = "roadmap"



router = routers.SimpleRouter()
router.register('roadmap',roadmap, basename = "roadmap"),


urlpatterns = [
    path("", include(router.urls)),

]
