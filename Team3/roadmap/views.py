from urllib import request
from .models import HashtagModels, StepsModels,RoadmapModels,Like , Comment
from .serializers import HashtagSerializers,RoadmapSerializers,StepsSerializers ,LikeSer,LikeUpdateSer , CommentSer ,CommentUpdateSer
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated ,IsAuthenticatedOrReadOnly ,AllowAny
from .permissions import IsOwnerOrReadOnly ,IsSuperUserOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter ,OrderingFilter
from django.shortcuts import get_object_or_404
from rest_framework.decorators import action

class RoadmapViews(ModelViewSet):
    queryset=RoadmapModels.objects.all()
    serializer_class = RoadmapSerializers
    filter_backends = [SearchFilter , DjangoFilterBackend]
    search_fields = ['title','description','category__title','hashtag__title']

    def perform_create(self, serializer_class):
        serializer_class.save(owner=self.request.user)

    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [AllowAny]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsOwnerOrReadOnly ]
        return [permission() for permission in permission_classes]



class StepsViews(ModelViewSet):
    queryset=StepsModels.objects.all().order_by('id')
    serializer_class = StepsSerializers

    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [AllowAny]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsOwnerOrReadOnly ]
        return [permission() for permission in permission_classes]

    # def get_queryset(self):
    #     if self.request.GET.get('action') == "create":
    #         art = get_object_or_404(Film,pk=self.request.GET.get('pk'))
    #         setattr(art,'status','p')
    #         art.save()
    #     return Film.objects.filter(creator=self.request.user)
    #     return StepsModels.objects.filter(RoadmapModels.owner ,StepsModels.owner )

    

class HashtagViews(ModelViewSet):
    queryset = HashtagModels.objects.all()
    serializer_class=HashtagSerializers



class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSer 
    permission_classes = [
        IsAuthenticated,
        IsOwnerOrReadOnly,
    ]
    filter_backends = [OrderingFilter]
    ordering = ['-p_date']

    def perform_create(self ,serializer):
        return serializer.save(owner = self.request.user)

    def update(self ,request , pk=None):
        comment = get_object_or_404(Comment ,id = pk)
        self.check_object_permissions(request , comment)
        serializer = CommentUpdateSer(comment ,data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        comment = serializer.data
        return Response(comment)

    @action(detail=True)
    def get_comments(self ,request ,pk = None):
        roadmap = get_object_or_404(RoadmapModels ,pk = pk)
        comments = Comment.objects.filter(roadmap = roadmap).order_by('-p_date')
        return Response( CommentSer(comments ,many = True).data )



class LikeViewSet(ModelViewSet):
    queryset = Like.objects.all()
    serializer_class = LikeSer
    permission_classes = [
        IsAuthenticated,
        IsOwnerOrReadOnly,
    ]

    def perform_create(self ,serializer):
        return serializer.save(owner = self.request.user)

    def create(self ,request , pk=None):
        serializer = self.get_serializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(owner = self.request.user)
        roadmap_id = serializer.data["roadmap"]
        roadmap = RoadmapModels.objects.get(id = roadmap_id)
        return Response(RoadmapSerializers(roadmap).data)

    def update(self ,request , pk=None):
        like = get_object_or_404(Like ,id = pk)
        roadmap = like.roadmap
        self.check_object_permissions(request , like)
        serializer = LikeUpdateSer(like ,data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(RoadmapSerializers(roadmap).data)

    def destroy(self ,request , pk=None):
        like = get_object_or_404(Like ,id = pk)
        roadmap = like.roadmap
        self.check_object_permissions(request , like)
        like.delete() 
        return Response(RoadmapSerializers(roadmap).data)