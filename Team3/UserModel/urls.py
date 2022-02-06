from django.urls import path, include
from UserModel.views import UserRegister
from rest_framework import routers
# from rest_framework_simplejwt import views as jwt_views

app_name = "UserModel"



router = routers.SimpleRouter()
router.register('signup',UserRegister, basename = "SignUp")

urlpatterns = [
    path("", include(router.urls)),
    # path('api/token/', jwt_views.TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # path('api/token/refresh/', jwt_views.TokenRefreshView.as_view(), name='token_refresh'),

]

