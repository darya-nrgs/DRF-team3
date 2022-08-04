from .models import category
from .serializers import CategorySerializers 
from .permissions import IsStaffOrReadOnly
from rest_framework import generics

# Create your views here.
class CategoryView(generics.ListCreateAPIView):
    queryset=category.objects.all()
    serializer_class=CategorySerializers
    permission_classes = (IsStaffOrReadOnly,)




