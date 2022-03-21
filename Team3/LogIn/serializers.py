# from ssl import _PasswordType
from rest_framework import serializers
from LogIn.models import Sign_Up_Model
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

# from django.contrib.auth import get_user_model


class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sign_Up_Model
        fields = '__all__'
        # extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = Sign_Up_Model(
            email=validated_data['email'],
            user=validated_data['user'],
            password = make_password(validated_data['password'],salt="0Rkm7Kb0oHcEGpR0"),
            fname=validated_data['fname'],
            lname=validated_data['lname'],
        )
        # user.set_password(validated_data['password'])
        user.save()
        return user


    # def create(self, validated_data):
    #     password = validated_data.pop('password')
    #     user = Sign_Up_Model(**validated_data)
    #     user.set_password(password)
    #     user.save()
    #     return user
