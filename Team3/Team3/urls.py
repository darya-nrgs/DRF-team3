"""Team3 URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
from dj_rest_auth.views import PasswordResetConfirmView
from django.views.generic import TemplateView





urlpatterns = [
    path('admin/', admin.site.urls),
    path("",include("LogIn.urls")),
    path('signup/rest-auth/', include('dj_rest_auth.urls')),
    path('signup/rest-auth/registration/', include('dj_rest_auth.registration.urls')),
    path('signup/rest-auth/password/reset/confirm/<uidb64>/<token>/', PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    # path('signup/rest-auth/registration/account-confirm-email/(?P<key>[-:\w]+)/$', TemplateView.as_view(),name='account_confirm_email'),

    
    #Build a template to congradulate users for registration
    
    # path('auth/google', GoogleLogin.as_view(), name='google_login'),


]

