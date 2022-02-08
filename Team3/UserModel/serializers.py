from rest_framework import serializers
from UserModel.models import Users
# import re
# from rest_auth.views.LoginView import authenticate
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class SignInUserSerializer(TokenObtainPairSerializer):
    class Meta:
        model = Users
    
        def validate(self, attrs):
            credentials = {
                'username': '',
                'password': attrs.get("password")
            }

            # This is answering the original question, but do whatever you need here. 
            # For example in my case I had to check a different model that stores more user info
            # But in the end, you should obtain the username to continue.
            user_obj = Users.objects.filter(email=attrs.get("username")).first() or Users.objects.filter(username=attrs.get("username")).first()
            if user_obj:
                credentials['username'] = user_obj.username

            return super().validate(credentials)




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
    
    
    

    # def validate(self, attrs):
    #     email = attrs.get('phone')
    #     password = attrs.get('password')

    #     if email and password:
    #         if Users.objects.filter(email=email).exists():
    #             user = authenticate(request=self.context.get('request'),
    #                                 email=email, password=password)

    #         else:
    #             msg = {'detail': 'Phone number is not registered.',
    #                    'register': False}
    #             raise serializers.ValidationError(msg)

    #         if not user:
    #             msg = {
    #                 'detail': 'Unable to log in with provided credentials.', 'register': True}
    #             raise serializers.ValidationError(msg, code='authorization')

    #     else:
    #         msg = 'Must include "username" and "password".'
    #         raise serializers.ValidationError(msg, code='authorization')

    #     attrs['user'] = user
    #     return attrs



