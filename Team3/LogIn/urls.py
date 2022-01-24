from django.urls import path, include
from LogIn.views import Signup
from rest_framework import routers

app_name = "LogIn"



router = routers.SimpleRouter()
router.register('signup',Signup , basename = "SignUp")

urlpatterns = [
    path("", include(router.urls)),

]

