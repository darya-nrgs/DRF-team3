from rest_framework import serializers
from .models import Hashtag,roadmapmodel




class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =Hashtag
        fields ='__all__'
        

class roadmap(serializers.ModelSerializer):
    
    # def is_named_bar(self, roadmapmodel):
    #       return roadmapmodel.author == "" 

    class Meta:
        model =roadmapmodel
        fields ='__all__'
<<<<<<< HEAD
        extra_kwargs = {'author': {'default': serializers.CurrentUserDefault()}}
        # extra_kwargs = {'author': {'read_only':True}}


class Steps(serializers.ModelSerializer):
    class Meta:
        models=Steps
        fields='__all__'
        extra_kwargs = {'p_id': {'default': serializers.CurrentUserDefault()}}
=======
        # exclude = ('author')
        # extra_kwargs = {'author': {'default': serializers.CurrentUserDefault()}}
        # extra_kwargs = {'author': {'write_only':True}}
    # roadmapmodel = serializer.save(owner=request.user)
    # def validate_user(self, value):         
    #     return self.context['request'].user
    
    # def create(self,validated_data):
    #     roadmap = roadmapmodel(
    #         title =validated_data["title"],
    #         created_at=validated_data["created_at"],
    #         date_modified=validated_data["date_modified"],
    #         is_deletef=validated_data["is_deletef"],
    #         description=validated_data["description"],
    #         author=validated_data["author"],
    #         thumbnail=validated_data["thumbnail"]
    #     )
    #     roadmap.set_password(validated_data['password'])
    #     roadmap.save()
    #     return roadmap
>>>>>>> d7683a98b452819492228cdc4464c8e758852ece
