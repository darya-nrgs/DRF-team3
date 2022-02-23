from rest_framework import serializers
from UserModel.models import Users
from django.contrib.auth import authenticate


class SignInSerializer(serializers.Serializer):
    class Meta:
        UserModel=Users

    def validate_username(self , value):
        filter_list = ['@' , '.']
        for i in filter_list:
            if i in value:
                raise serializers.ValidationError("Don't use bad world! : {}".format(i))

    UsernameOREmail = serializers.CharField(required=True)
    password = serializers.CharField(style={'input_type': 'password'})

    
    
    def validate(self, attrs):
        emailORusername = Users.objects.filter(email=attrs.get("UsernameOREmail")).first() or Users.objects.filter(username=attrs.get("UsernameOREmail")).first()
        password = attrs.get('password')

        if emailORusername is not None:
            credentials = {
                'username':emailORusername,
                'password': password
            }
            if all(credentials.values()):
                user = authenticate(**credentials)
                if user:
                    if not user.is_active:
                        msg = _('User account is disabled.')
                        raise serializers.ValidationError(msg)
                                    
            else:
                msg = ("email is not registered")
                raise serializers.ValidationError(msg)

            if not user:
                msg = ("Unable to log in with provided credentials")
                raise serializers.ValidationError(msg, code='authorization')
        
        else:
            msg = ("Account with this email/username does not exists")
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
        
    




