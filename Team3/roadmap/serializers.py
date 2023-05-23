from rest_framework import serializers
from .models import HashtagModels, StepsModels,RoadmapModels , Like ,Comment
from UserModel.serializers import SignupSerializer


class RoadmapSerializers(serializers.ModelSerializer):

    def get_owner(self ,obj):
        return {
            "username": obj.owner.username,
            "email": obj.owner.email,
            "fname": obj.owner.fname,
            "lname": obj.owner.lname,

        }
    owner = serializers.SerializerMethodField("get_owner")
    like_count = serializers.IntegerField(source='total_likes',read_only=True)
    class Meta:
        model = RoadmapModels
        fields = '__all__'
        read_only_fields = ['created_at','date_modified','owner']


class StepsSerializers(serializers.ModelSerializer):
    def get_owner(self ,obj):
        return {
            "username": obj.roadmap.owner.username,
            "email": obj.roadmap.owner.email,
        }
    owner = serializers.SerializerMethodField("get_owner")
    class Meta:
        model = StepsModels
        exclude = ["p_id"]
        read_only_fields = ['owner']
    def validate(self ,data):
        owner_id = self.context['request'].user.id
        roadmap = data['roadmap']
        if owner_id is not roadmap.owner.id :
            raise serializers.ValidationError("this roadmap doesn't blong to you")
        return data
    

class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =HashtagModels
        fields ='__all__'


class CommentSer(serializers.ModelSerializer):

    def get_owner(self ,obj):
        return {
            "username": obj.owner.username,
            "email": obj.owner.email,
            "fname": obj.owner.fname,
            "lname": obj.owner.lname,

        }
    owner = serializers.SerializerMethodField("get_owner")
    class Meta():
        model = Comment 
        fields = '__all__'
        read_only_fields = ['owner','u_date','p_date']

class CommentUpdateSer(serializers.ModelSerializer):

    def get_owner(self ,obj):
        return {
            "username": obj.owner.username,
            "email": obj.owner.email,
            "fname": obj.owner.fname,
            "lname": obj.owner.lname,

        }
    owner = serializers.SerializerMethodField("get_owner")
    class Meta():
        model = Comment 
        fields = '__all__'
        read_only_fields = ['roadmap','owner','u_date','p_date']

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