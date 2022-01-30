from ctypes.wintypes import BOOL
from rest_framework.permissions import BasePermission , SAFE_METHODS

class IsSuperUser(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user and request.user.is_superuser
        )


class AllowAny(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user and request.user.is_allowany
        )


# class IsStaffOrReadOnly(BasePermission):
#     def has_permission(self, request, view):
#         return bool(
#             request.method in SAFE_METHODS or
#             request.user and
#             request.user.is_staff
#         )
#         # SAFE_METHOD includs get , head , options 



# class IsAuthorOrReadOnly(BasePermission):
#     def has_object_permission(self, request, view, obj):
#         if request.method in SAFE_METHODS:
#             return True

#         return bool(
#             request.user.is_authenticated and
#             request.user.is_superuser or
#             obj.author == request.user
#         )



class IsSuperUserOrStaffReadOnly(BasePermission):
    def has_permission(self, request, view):
        return bool(
            # get access to authors readonly
            request.method in SAFE_METHODS and
            request.user and
            request.user.is_staff or
            # get access to superuser full
            request.user and
            request.user.is_superuser
        )


