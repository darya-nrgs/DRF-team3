from .models import category
from .serializers import CategorySerializers
from .permissions import IsStaffOrReadOnly
from rest_framework import generics
from rest_framework.filters import SearchFilter
# Create your views here.
class CategoryView(generics.ListCreateAPIView):
    queryset=category.objects.all()
    serializer_class=CategorySerializers
    permission_classes = (IsStaffOrReadOnly,)
    filter_backends = [SearchFilter]
    search_fields = ['title']
    