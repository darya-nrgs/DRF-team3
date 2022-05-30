from .models import Hashtag,roadmapmodel
from .serializers import HashtagSerializers,roadmap
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import status

# Create your views here.


# class HasgtagView():

class roadmap(ModelViewSet):
    queryset=roadmapmodel.objects.all()
    serializer_class = roadmap
    def create(self, request, *args, **kwargs): 
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True) 

        serializer.save(author=request.user)
        headers = self.get_success_headers(serializer.data) 
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    # def post(self, request, format=None):
    #     """Post companies data."""
    #     serializer = roadmap(data=request.data)
    #     if serializer.is_valid():
    #         serializer.save(author=request.user) # pass current user
    #         return Response(serializer.data, status=status.HTTP_201_CREATED)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    # def current_user(request):
    #     current_user = request.user
        