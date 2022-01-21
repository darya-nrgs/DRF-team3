from posixpath import basename
from django.urls import path, include
from .views import SignupViewSet
from rest_framework import routers

app_name = "LogIn"



router = routers.SimpleRouter()
router.register('',SignupViewSet ,basename = "singup")


urlpatterns = [
    path("", include(router.urls)),

]

# urlpatterns = [
#     path("", signup.as_view())

# ]
