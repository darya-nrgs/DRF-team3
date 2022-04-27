from rest_framework import serializers
from .models import Hashtag,roadmapmodel




class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =Hashtag
        fields ='__all__'
        

class roadmap(serializers.ModelSerializer):
    class Meta:
        model =roadmapmodel
        fields ='__all__'
        extra_kwargs = {'author': {'default': serializers.CurrentUserDefault()}}
        # extra_kwargs = {'author': {'read_only':True}}


class Steps(serializers.ModelSerializer):
    class Meta:
        models=Steps
        fields='__all__'
        extra_kwargs = {'p_id': {'default': serializers.CurrentUserDefault()}}
