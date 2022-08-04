from django.urls import path
from .views import CategoryView 

app_name = "UserModel"

urlpatterns = [
    path("",CategoryView.as_view() ,name='category'),

]