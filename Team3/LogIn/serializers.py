from rest_framework import serializers
from LogIn.models import Sign_Up_Model

# from django.contrib.auth import get_user_model


class SignupSerializer(serializers.ModelSerializer):
    #  class Meta:
    #      model = Sign_Up_Model
    #      fields = '__all__'
# class CreateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sign_Up_Model
        fields = '__all__'
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = Sign_Up_Model(
            email=validated_data['email'],
            username=validated_data['username']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user