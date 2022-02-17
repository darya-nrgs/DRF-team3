# from .models import Users
from django.utils.translation import gettext_lazy as _
from rest_framework import exceptions
from django.http import JsonResponse

class SimpleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.user.username != "" and request.user.is_deleted == True:
            # if request.user.is_deleted == True:
            print(request.user.is_deleted)
            # and request.user.is_deleted == True
            # a = Users.objects.first
        
            # msg = _('Must include email and password')
            # raise exceptions.ValidationError(msg,402)
            # return JsonResponse({'logout': True})

        # Code to be executed for each request/response after
        # the view is called.

        return response