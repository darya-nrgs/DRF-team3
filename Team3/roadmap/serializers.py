from attr import field
from rest_framework import serializers
<<<<<<< HEAD
from .models import Hashtag,roadmapmodel,Steps
=======
from .models import Hashtag, Steps,roadmapmodel
>>>>>>> 26c23966502aa4d561f3a9a03950127a14633d5e




class HashtagSerializers(serializers.ModelSerializer):
    class Meta:
        model =Hashtag
        fields ='__all__'
        
class Stepss(serializers.ModelSerializer):
    class Meta:
        model = Steps
        fields = '__all__'
    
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
    
    

