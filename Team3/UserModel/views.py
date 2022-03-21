from .models import Users
from .serializers import SignupSerializerAdmin 
from rest_framework.viewsets import ModelViewSet
from .permissions import IsSuperUserOrStaffReadOnly , IsSuperUser
# from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
# from allauth.socialaccount.providers.oauth2.client import OAuth2Client
# from rest_auth.registration.views import SocialConnectView



# class GoogleLogin(SocialLoginView):
#     adapter_class = GoogleOAuth2Adapter
#     client_class = OAuth2Client


class UserRegister(ModelViewSet):
    queryset=Users.objects.all()
    serializer_class = SignupSerializerAdmin
    ordering_field = []
    permission_classes = (IsSuperUserOrStaffReadOnly,)
