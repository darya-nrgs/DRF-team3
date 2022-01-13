from django.contrib.auth.models import Sign_Up_Model
from rest_framework import serializers
# from django.contrib.auth import get_user_model


class SignupSerializer(serializers.Serializer):
     class Meta:
         model=Sign_Up_Model
         fields="__all__"
