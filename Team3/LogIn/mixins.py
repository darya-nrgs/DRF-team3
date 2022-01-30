from django.core.exceptions import PermissionDenied

class lrg():
    """Verify that the current user is authenticated."""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated():
            raise PermissionDenied
        # return super(LoginRequiredMixin, self).dispatch(request, *args, **kwargs)