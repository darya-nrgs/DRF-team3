from rest_framework import serializers
from UserModel.models import Users
from django.contrib.auth import authenticate
import re


class SignInSerializer(serializers.Serializer):
    class Meta:
        UserModel=Users

    UsernameOREmail = serializers.CharField(required=True)
    password = serializers.CharField(style={'input_type': 'password'})


    
    def validate(self, attrs):
        UsernameOREmail = attrs.get('UsernameOREmail')
        password = attrs.get('password')
        
        regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        if(re.fullmatch(regex, UsernameOREmail)):
            email = UsernameOREmail
            password = attrs.get('password')

            if email and password:
                if Users.objects.filter(email=email).exists():
                    a = Users.objects.get(email=email)
                    
                    
                    user = authenticate(request=self.context.get('request'),
                                        username=a.username, password=password)
                                       
                else:
                    msg = ("email is not registered")
                    raise serializers.ValidationError(msg)

                if not user:
                    msg = ("Unable to log in with provided credentials")
                    raise serializers.ValidationError(msg, code='authorization')

            else:
                msg = str(email)
                raise serializers.ValidationError(msg, code='authorization')

            attrs['user'] = user
            return attrs
            
            
        else:
            username = UsernameOREmail
            password = attrs.get('password')

            if username and password:
                if Users.objects.filter(username=username).exists():
                    user = authenticate(request=self.context.get('request'),
                                        username=username, password=password)

                else:
                    msg = {'detail': 'username is not registered.',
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





class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['username','fname','lname','email']



        
class SignupSerializerAdmin(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = '__all__'
        
    




