from django.urls import path, include
from .views import CategoryView

app_name = "UserModel"

urlpatterns = [
    path("cat/",CategoryView.as_view() ,name='category'),

]