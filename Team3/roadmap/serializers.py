from rest_framework import serializers
from .models import Hashtag,roadmapmodel,Steps




class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =Hashtag
        fields ='__all__'
        

class roadmap(serializers.ModelSerializer):
    


    class Meta:
        model =roadmapmodel
        fields ='__all__'
        # extra_kwargs = {'author': {'default': serializers.CurrentUserDefault()}}
        # extra_kwargs = {'author': {'read_only':True}}


class Steps(serializers.ModelSerializer):
    class Meta:
        models=Steps
        fields='__all__'
        read_only_fields = ('author')
        
        # exclude = ('author')
        # extra_kwargs = {'author': {'default': serializers.CurrentUserDefault()}}
        # extra_kwargs = {'author': {'write_only':True}}
    # roadmapmodel = serializer.save(owner=request.user)
    # def validate_user(self, value):         
    #     return self.context['request'].user
    
    

