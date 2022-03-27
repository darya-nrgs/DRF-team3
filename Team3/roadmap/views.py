from .models import Hashtag,roadmapmodel
from .serializers import HashtagSerializers,roadmap
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.viewsets import ModelViewSet

# Create your views here.


# class HasgtagView():

class roadmap(ModelViewSet):
    queryset=roadmapmodel.objects.all()
    serializer_class = roadmap
    # def current_user(request):
    #     current_user = request.user
        