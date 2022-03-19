from rest_framework import serializers
from .models import Hashtag




class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =Hashtag
        fields ='__all__'