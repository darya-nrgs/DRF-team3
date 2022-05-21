from pyparsing import null_debug_action
from .models import Hashtag, Steps,roadmapmodel
from .serializers import HashtagSerializers,roadmap,Stepss
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import status

# Create your views here.


# class HasgtagView():
class steps(ModelViewSet):
    queryset=Steps.objects.all()
    serializer_class = Stepss
class roadmap(ModelViewSet):
    queryset=roadmapmodel.objects.all()
    serializer_class = roadmap
    
    def perform_create(self, serializer_class):
        serializer_class.save(author=self.request.user)
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    # def post(self, request, format=None):
    #     """Post companies data."""
    #     serializer = roadmap(data=request.data)
    #     if serializer.is_valid():
    #         serializer.save(author=request.user) # pass current user
    #         return Response(serializer.data, status=status.HTTP_201_CREATED)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    # def current_user(request):
    #     current_user = request.user
        