from warnings import filters
from .models import HashtagModels, StepsModels,RoadmapModels,LikeModels , CommentModel
from .serializers import HashtagSerializers,RoadmapSerializers,StepsSerializers ,LikeSerializers , CommentSerializers
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics 
from rest_framework.mixins import UpdateModelMixin , DestroyModelMixin
from rest_framework.filters import SearchFilter


class RoadmapViews(ModelViewSet):
    queryset=RoadmapModels.objects.all()
    serializer_class = RoadmapSerializers


    def perform_create(self, serializer_class):
        serializer_class.save(author=self.request.user)


class StepsViews(ModelViewSet):
    queryset=StepsModels.objects.all()
    serializer_class = StepsSerializers



class HashtagViews(ModelViewSet):
    queryset = HashtagModels.objects.all()
    
    serializer_class=HashtagSerializers
    filter_backends = [DjangoFilterBackend , SearchFilter ]
    filterset_fields = ['title']
    search_fields = ['title']


class LikesViews(generics.CreateAPIView, UpdateModelMixin, DestroyModelMixin):
    queryset =LikeModels.objects.all()
    serializer_class =LikeSerializers
    permission_classes=[IsAuthenticated]

    def get_object(self):
        roadmap = self.request.query_params.get('roadmap')
        user = self.request.user.id
        return self.get_queryset().filter(roadmap=roadmap, user=user)

    
    def post(self, request, *args, **kwargs):
        data = self.get_data(request)
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response('Like has been saved')

    # def put(self, request, *args, **kwargs):
    #     data = self.get_data(request)
    #     like_instance = LikeModels.objects.get(user=request.user, roadmap_id=int(data['roadmap']))
    #     serializer = self.get_serializer(instance=like_instance, data=data)
    #     serializer.is_valid(raise_exception=True)
    #     serializer.save()
    #     return Response('Your response')

    # def delete(self, request, *args, **kwargs):
    #     return self.destroy(request, *args, **kwargs)


    def get_data(self, request):
        data = request.data.copy()
        # data['roadmap'] = self.request.query_params.get('roadmap')
        data['user'] = request.user.id
        return data
    
    def perform_create(self, serializer_class):
        serializer_class.save(author=self.request.user)

class CommentViews(ModelViewSet):
    queryset=CommentModel.objects.all()
    serializer_class = CommentSerializers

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
        