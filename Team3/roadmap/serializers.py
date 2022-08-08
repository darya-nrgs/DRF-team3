from rest_framework import serializers
from .models import HashtagModels, StepsModels,RoadmapModels , LikeModels ,CommentModel


class RoadmapSerializers(serializers.ModelSerializer):
    like_count = serializers.IntegerField(
        source='Likes.count',
        read_only=True
    )
    class Meta:
        model = RoadmapModels
        fields = '__all__'
    
        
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
        model = CommentModel
        fields ='__all__'
    

    
    
    

