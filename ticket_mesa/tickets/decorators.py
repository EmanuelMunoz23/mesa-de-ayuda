from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def login_requerido(view_func):
    """Exige que haya un usuario logueado (cualquier rol)."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if 'usuario_id' not in request.session:
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper


def solo_administrador(view_func):
    """Exige que el usuario logueado tenga cargo = administrador."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.session.get('cargo') != 'administrador':
            messages.error(request, 'No tienes permiso para acceder a esta página.')
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper