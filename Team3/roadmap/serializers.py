from rest_framework import serializers
from .models import HashtagModels, StepsModels,RoadmapModels , Like ,Comment
from UserModel.serializers import SignupSerializer

class RoadmapSerializers(serializers.ModelSerializer):
    owner = serializers.SerializerMethodField()
    like_count = serializers.IntegerField(
        source='total_likes',read_only=True)
    class Meta:
        model = RoadmapModels
        fields = '__all__'
        read_only_fields = ['created_at','date_modified','owner']
        
    
    def get_owner(self ,obj):
        return SignupSerializer(obj.owner).data
    
        
class StepsSerializers(serializers.ModelSerializer):
    # p_id = serializers.ChoiceField(StepsModels.objects.filter(roadmap="_roadmap"))

    # def _roadmap(self, obj):
    #     request = self.context.get('roadmap', None)
    #     if request:
    #         return request
    class Meta:
        model = StepsModels
        exclude = ["p_id"]
        owner = RoadmapSerializers
        # read_only_fields = ['owner']
        
    def validate(self ,data):
        owner_id = self.context['request'].user.id
        roadmap = data['roadmap']
        # roadmap = data['roadmap']
        # like = Like.objects.filter(owner = owner_id ,roadmap = roadmap.id)
        # if like.exists():
        if owner_id is not roadmap.owner.id :
            raise serializers.ValidationError("this roadmap doesn't blong to you")
        return data

       
    # try:
    #     StepsModels.objects.filter(owner = user ,roadmap = roadmap )
    #     return True
    # except StepsModels.DoesNotExist as e:
    #     return False

    

class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =HashtagModels
        fields ='__all__'


class CommentSer(serializers.ModelSerializer):
    owner = serializers.SerializerMethodField()
    class Meta():
        model = Comment 
        fields = '__all__'
        read_only_fields = ['owner','u_date','p_date']
    
    def get_owner(self ,obj):
        return SignupSerializer(obj.owner).data

class CommentUpdateSer(serializers.ModelSerializer):
    owner = serializers.SerializerMethodField()
    class Meta():
        model = Comment 
        fields = '__all__'
        read_only_fields = ['roadmap','owner','u_date','p_date']

    def get_owner(self ,obj):
        return SignupSerializer(obj.owner).data

# like serializer 
class LikeSer(serializers.ModelSerializer):
    class Meta():
        model = Like 
        fields = '__all__'
        read_only_fields = ['owner',]
    
    def validate(self ,data):
        owner_id = self.context['request'].user.id
        roadmap = data['roadmap']

        like = Like.objects.filter(owner = owner_id ,roadmap = roadmap.id)
        if like.exists():
            raise serializers.ValidationError("this like with this user and post already exists")
        return data


# like Update serializer 
class LikeUpdateSer(serializers.ModelSerializer):
    class Meta():
        model = Like 
        fields = '__all__'
        read_only_fields = ['owner','roadmap']