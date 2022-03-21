from dataclasses import fields
from rest_framework import serializers
from .models import category

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=category
        fields='__all__'
        
    