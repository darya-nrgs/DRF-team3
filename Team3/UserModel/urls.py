from django.urls import path, include
from UserModel.views import UserRegister 
from rest_framework import routers

app_name = "UserModel"



router = routers.SimpleRouter()
router.register('signup',UserRegister, basename = "SignUp"),


urlpatterns = [
    path("", include(router.urls)),

]
