from .models import category
from .serializers import CategorySerializers
from .permissions import IsStaffOrReadOnly
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
# Create your views here.
class CategoryView(generics.ListCreateAPIView):
    queryset=category.objects.all()
    serializer_class=CategorySerializers
    permission_class=[IsStaffOrReadOnly]
    search_fields = [
    "title"
]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["title"]
    
    