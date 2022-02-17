from rest_framework import serializers
from UserModel.models import Users
from dj_rest_auth.serializers import LoginSerializer


from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

# class SignInSerializer(TokenObtainPairSerializer ):
#     class Meta:
#         model = Users
#     def validate(self, attrs):
#         credentials = {
#             'username': '',
#             'password': attrs.get("password")
#         }
#         user_obj = Users.objects.filter(email=attrs.get("username")).first() or Users.objects.filter(username=attrs.get("username")).first()
#         if user_obj:
#             credentials['username'] = user_obj.username

#         return super().validate(credentials)
        
        

    
# class SignInSerializer(LoginSerializer):
#     class Meta:
        
#         model = Users

#     def _validate_username_email(self, EmailUsername, password):
#         if email and password:
#             user = self.authenticate(EmailUsername=email, password=password)
#         elif username and password:
#             user = self.authenticate(EmailUsername=username, password=password)
#         else:
#             msg = _('Must include either "username" or "email" and "password".')
#             raise exceptions.ValidationError(msg)

#         return user

#     EmailUsername = serializers.CharField()
#     password = serializers.CharField(
#         style={'input_type': 'password'}, trim_whitespace=False)
from django.conf import settings
from django.urls import exceptions as url_exceptions
from django.contrib.auth import authenticate, get_user_model
import re

UserModel = get_user_model()
class SignInSerializer(serializers.Serializer):
    usernameoremail = serializers.CharField(required=False, allow_blank=True)
    # email = serializers.EmailField(required=False, allow_blank=True)
    password = serializers.CharField(style={'input_type': 'password'})


    # def authenticate(self, **kwargs):
    #     return authenticate(self.context['request'], **kwargs)
    
    # def _validate_usernameoremail(self,usernameoremail,password):
    #     regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    #     if(re.fullmatch(regex, usernameoremail)):
    #         email = usernameoremail
    #         user = self.authenticate(email=email, password=password)
            
    #     else:
    #         username = usernameoremail
    #         user = self.authenticate(username=username, password=password)
    #     return user
    
    def validate(self, attrs):
        usernameoremail = attrs.get('usernameoremail')
        password = attrs.get('password')
        
        regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        if(re.fullmatch(regex, usernameoremail)):
            email = usernameoremail
            
            # email = attrs.get('email')
            password = attrs.get('password')
            
            # msg = str(email)
            # raise serializers.ValidationError(msg, code='authorization')

            if email and password:
                # email = attrs.get('email')
                if Users.objects.filter(email=email).exists():
                    a = Users.objects.get(email=email)
                    
                    
                    user = authenticate(request=self.context.get('request'),
                                        username=a.username, password=password)
                    
                    # msg = (a.username)
                    # raise serializers.ValidationError(msg)
                                       
                else:
                    msg = ("as")
                    raise serializers.ValidationError(msg)

                if not user:
                    msg = ("asdasd")
                    # {
                    #     'detail': 'Unableemail to log in with provided credentials.', 'register': True}
                    raise serializers.ValidationError(msg, code='authorization')

            else:
                msg = str(email)
                raise serializers.ValidationError(msg, code='authorization')

            attrs['user'] = user
            return attrs
            
            
        else:
            username = usernameoremail
            # username = attrs.get('username')
            password = attrs.get('password')

            if username and password:
                if Users.objects.filter(username=username).exists():
                    user = authenticate(request=self.context.get('request'),
                                        username=username, password=password)
                    # msg = str(user)
                    # raise serializers.ValidationError(msg)

                else:
                    msg = {'detail': 'Phone number is not registered.',
                        'register': False}
                    raise serializers.ValidationError(msg)

                if not user:
                    msg = {
                        'detail': 'Unable to log in with provided credentials.', 'register': True}
                    raise serializers.ValidationError(msg, code='authorization')

            else:
                msg = 'Must include "" and "password".'
                raise serializers.ValidationError(msg, code='authorization')

            attrs['user'] = user
            return attrs

        
    
    

    # def _validate_email(self, email, password):
    #     if email and password:
    #         user = self.authenticate(email=email, password=password)
    #     else:
    #         msg = _('Must include "email" and "password".')
    #         raise exceptions.ValidationError(msg)

    #     return user

    # def _validate_username(self, usernameoremail, password):
    #     if usernameoremail and password:
    #         user = self.authenticate(username=usernameoremail, password=password)
    #     else:
    #         msg = _('Must include "username" and "password".')
    #         raise exceptions.ValidationError(msg)

    #     return user

    # def _validate_username_email(self, username, email, password):
    #     if email and password:
    #         user = self.authenticate(email=email, password=password)
    #     elif username and password:
    #         user = self.authenticate(username=username, password=password)
    #     else:
    #         msg = _('Must include either "username" or "email" and "password".')
    #         raise exceptions.ValidationError(msg)

    #     return user

    # def get_auth_user_using_allauth(self, username, email, password):
    #     from allauth.account import app_settings

    #     # Authentication through email
    #     if app_settings.AUTHENTICATION_METHOD == app_settings.AuthenticationMethod.EMAIL:
    #         return self._validate_email(email, password)

    #     # Authentication through username
    #     if app_settings.AUTHENTICATION_METHOD == app_settings.AuthenticationMethod.USERNAME:
    #         return self._validate_username(username, password)

    #     # Authentication through either username or email
    #     return self._validate_username_email(username, email, password)

    # def get_auth_user_using_orm(self, username, email, password):
    #     if email:
    #         try:
    #             username = UserModel.objects.get(email__iexact=email).get_username()
    #         except UserModel.DoesNotExist:
    #             pass

    #     if username:
    #         return self._validate_username_email(username, '', password)

    #     return None

    # def get_auth_user(self, username, email, password):
    #     """
    #     Retrieve the auth user from given POST payload by using
    #     either `allauth` auth scheme or bare Django auth scheme.

    #     Returns the authenticated user instance if credentials are correct,
    #     else `None` will be returned
    #     """
    #     if 'allauth' in settings.INSTALLED_APPS:

    #         # When `is_active` of a user is set to False, allauth tries to return template html
    #         # which does not exist. This is the solution for it. See issue #264.
    #         try:
    #             return self.get_auth_user_using_allauth(username, email, password)
    #         except url_exceptions.NoReverseMatch:
    #             msg = _('Unable to log in with provided credentials.')
    #             raise exceptions.ValidationError(msg)
    #     return self.get_auth_user_using_orm(username, email, password)

    # @staticmethod
    # def validate_auth_user_status(user):
    #     if not user.is_active:
    #         msg = _('User account is disabled.')
    #         raise exceptions.ValidationError(msg)

    # @staticmethod
    # def validate_email_verification_status(user):
    #     from allauth.account import app_settings
    #     if app_settings.EMAIL_VERIFICATION == app_settings.EmailVerificationMethod.MANDATORY:
    #         email_address = user.emailaddress_set.get(email=user.email)
    #         if not email_address.verified:
    #             raise serializers.ValidationError(_('E-mail is not verified.'))

    # def validate(self, attrs):
    #     username = attrs.get('username')
    #     email = attrs.get('email')
    #     password = attrs.get('password')
    #     user = self.get_auth_user(username, email, password)

    #     if not user:
    #         msg = _('Unable to log in with provided credentials.')
    #         raise exceptions.ValidationError(msg)

    #     # Did we get back an active user?
    #     self.validate_auth_user_status(user)

    #     # If required, is the email verified?
    #     if 'dj_rest_auth.registration' in settings.INSTALLED_APPS:
    #         self.validate_email_verification_status(user)

    #     attrs['user'] = user
    #     return attrs




class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['username','fname','lname','email']



        
class SignupSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = '__all__'
        

# class LoginUserSerializer(serializers.Serializer):
#     model = Users
#     EmailUsername = serializers.CharField()
#     password = serializers.CharField(
#         style={'input_type': 'password'}, trim_whitespace=False)

#     def check(email):
        
#         regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
#         if((re.fullmatch(regex, email)) & (Users.email==email)):
#             return True
#         else:
#             return False
    




