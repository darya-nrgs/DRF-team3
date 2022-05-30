<<<<<<< HEAD
from .models import Hashtag,roadmapmodel
from .serializers import HashtagSerializers,roadmap
=======
from pyparsing import null_debug_action
from .models import Hashtag, Steps,roadmapmodel
from .serializers import HashtagSerializers,roadmap,Stepss
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
>>>>>>> 26c23966502aa4d561f3a9a03950127a14633d5e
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
<<<<<<< HEAD
    def create(self, request, *args, **kwargs): 
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True) 

        serializer.save(author=request.user)
        headers = self.get_success_headers(serializer.data) 
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

=======
    
    def perform_create(self, serializer_class):
        serializer_class.save(author=self.request.user)
>>>>>>> 26c23966502aa4d561f3a9a03950127a14633d5e
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    # def post(self, request, format=None):
    #     """Post companies data."""
    #     serializer = roadmap(data=request.data)
    #     if serializer.is_valid():
    #         serializer.save(author=request.user) # pass current user
    #         return Response(serializer.data, status=status.HTTP_201_CREATED)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    # def current_user(request):
    #     current_user = request.user
        