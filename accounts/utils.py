from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from accounts.models import RoleChoice


def login_required(func):
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated:
            return func(request, *args, **kwargs)
        else:
            raise redirect('accounts:login')
    return wrapper

def admin(func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != RoleChoice.ADMIN:
            raise PermissionDenied
        return func(request, *args, **kwargs)
    return wrapper

def user(func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != RoleChoice.ADMIN:
            raise PermissionDenied
        return func(request, *args, **kwargs)
    return wrapper



def permission_r(perm, login_url=None, raise_exception=False):
    def required(func):
        def wrapper(request, *args, **kwargs):
            #user = User.objects.get(username=request.user.username)
            if request.user.has_perm(perm):
                return func(request, *args, **kwargs)
            if raise_exception:
                raise PermissionDenied
            return redirect(login_url or 'accounts:login')
        return wrapper
    return required
