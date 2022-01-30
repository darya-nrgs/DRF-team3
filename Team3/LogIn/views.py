from LogIn.models import Users
from LogIn.serializers import SignupSerializer
from rest_framework.viewsets import ModelViewSet
from LogIn.permissions import IsSuperUserOrStaffReadOnly , IsSuperUser ,AllowAny
# from django.contrib.auth.models import User
# from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
# from allauth.socialaccount.providers.oauth2.client import OAuth2Client
# from rest_auth.registration.views import SocialConnectView


# class GoogleLogin(SocialLoginView):
#     adapter_class = GoogleOAuth2Adapter
#     client_class = OAuth2Client


class UserRegister(ModelViewSet):
    queryset=Users.objects.all()
    serializer_class = SignupSerializer
    ordering_field = []


    def get_permissions(self):
        if self.action in ['is_verified' ,'is_active' ,'is_superuser' ,'is_staff','created_at','updated_at','date_joined']:
            permission_classes = [IsSuperUserOrStaffReadOnly]
        else:
            permission_classes= [AllowAny]

    


















# from django.contrib.auth.models import User
# from rest_framework import status, viewsets
# from rest_framework.decorators import action
# from rest_framework.response import Response
# from myapp.serializers import UserSerializer, PasswordSerializer

# class UserViewSet(viewsets.ModelViewSet):
#     """
#     A viewset that provides the standard actions
#     """
#     queryset = User.objects.all()
#     serializer_class = UserSerializer

#     @action(detail=True, methods=['post'])
#     def set_password(self, request, pk=None):
#         user = self.get_object()
#         serializer = PasswordSerializer(data=request.data)
#         if serializer.is_valid():
#             user.set_password(serializer.validated_data['password'])
#             user.save()
#             return Response({'status': 'password set'})
#         else:
#             return Response(serializer.errors,
#                             status=status.HTTP_400_BAD_REQUEST)

#     @action(detail=False)
#     def recent_users(self, request):
#         recent_users = User.objects.all().order_by('-last_login')

#         page = self.paginate_queryset(recent_users)
#         if page is not None:
#             serializer = self.get_serializer(page, many=True)
#             return self.get_paginated_response(serializer.data)

#         serializer = self.get_serializer(recent_users, many=True)
#         return Response(serializer.data)