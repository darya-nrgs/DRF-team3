from rest_framework import serializers
from UserModel.models import Users
from dj_rest_auth.serializers import LoginSerializer


from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class SignInSerializer(TokenObtainPairSerializer ):
    class Meta:
        model = Users
    def validate(self, attrs):
        credentials = {
            'username': '',
            'password': attrs.get("password")
        }
        user_obj = Users.objects.filter(email=attrs.get("username")).first() or Users.objects.filter(username=attrs.get("username")).first()
        if user_obj:
            credentials['username'] = user_obj.username

        return super().validate(credentials)
        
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
    




