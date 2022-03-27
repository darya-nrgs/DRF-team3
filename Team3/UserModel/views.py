from .models import Users
from .serializers import SignupSerializerAdmin 
from rest_framework.viewsets import ModelViewSet
from .permissions import IsSuperUserOrStaffReadOnly 


class UserRegister(ModelViewSet):
    queryset=Users.objects.all()
    serializer_class = SignupSerializerAdmin
    ordering_field = []
    permission_classes = (IsSuperUserOrStaffReadOnly,)
