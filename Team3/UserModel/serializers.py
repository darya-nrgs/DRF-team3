from rest_framework import serializers
from UserModel.models import Users
# from django.contrib.auth.models import User

# from django.contrib.auth import get_user_model


class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['username','fname','lname','email']
class SignupSerializer1(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = '__all__'
#         extra_kwargs = {'password': {'write_only': True}}

    # def create(self, validated_data):
    #     user = User(
    #         email=validated_data['email'],
    #         username=validated_data['username']
    #     )
    #     user.set_password(validated_data['password'])
    #     user.save()
    #     return user


    # def create(self, validated_data):
    #     password = validated_data.pop('password')
    #     user = Users(**validated_data)
    #     user.set_password(password)
    #     user.save()
    #     return user
