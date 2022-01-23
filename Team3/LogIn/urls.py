from django.urls import path, include
from LogIn.views import signup
from rest_framework import routers

app_name = "LogIn"



# router = routers.SimpleRouter()
# router.register('signup',Signupviewset , basename = "SignUp")

# urlpatterns = [
#     path("", include(router.urls)),

# ]

urlpatterns = [
    path("", signup.as_view())

]
