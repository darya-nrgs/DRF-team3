# from .models import Users
from django.utils.translation import gettext_lazy as _
from rest_framework import exceptions
from django.http import JsonResponse
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework import status


class SimpleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.user.username != "" and request.user.is_deleted == True:
            # if request.user.is_deleted == True:
            # print(request.user.is_deleted)
            return Response(
            {'detail': _('Password reset e-mail has been sent.')},
            status=status.HTTP_200_OK,
        )

        return response