from attr import field
from rest_framework import serializers
from .models import HashtagModels, StepsModels,RoadmapModels , LikeModels


class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =HashtagModels
        fields ='__all__'
        
class StepsSerializers(serializers.ModelSerializer):
    class Meta:
        model = StepsModels
        fields = '__all__'
    
class RoadmapSerializers(serializers.ModelSerializer):
    
    class Meta:
        model =RoadmapModels
        fields ='__all__'


class LikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = LikeModels
        fields='__all__'

    
    

