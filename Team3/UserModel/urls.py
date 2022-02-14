from django.urls import path, include
from UserModel.views import UserRegister 
from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import SignInSerializer

app_name = "UserModel"



router = routers.SimpleRouter()
router.register('signup',UserRegister, basename = "SignUp"),
# router.register('login', Login.as_view(), basename = "login")

urlpatterns = [
    path("", include(router.urls)),
    path('registration', TokenObtainPairView.as_view(serializer_class=SignInSerializer)),
    # path("login/",Login.as_view(),name="login")
    # path('login',UserSignIn.as_view(),name="login" ),
]
