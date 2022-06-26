from rest_framework import serializers
from .models import HashtagModels, StepsModels,RoadmapModels , LikeModels,Comment
from .models import HashtagModels, StepsModels,RoadmapModels , LikeModels ,CommentModels


class RoadmapSerializers(serializers.ModelSerializer):
    
    class Meta:
        model =RoadmapModels
        fields ='__all__'
        
class StepsSerializers(serializers.ModelSerializer):
    class Meta:
        model = StepsModels
        fields = '__all__'
    

class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =HashtagModels
        fields ='__all__'

class LikeSerializers(serializers.ModelSerializer):
    class Meta:
        model = LikeModels
        fields='__all__'

class CommentSerializers(serializers.ModelSerializer):
    class Meta:
        model = CommentModels
        fields ='__all__'
    
class CommentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields='__all__'
    
    
    

