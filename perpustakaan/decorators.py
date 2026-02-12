from django.shortcuts import redirect
from django.contrib import messages
from functools import wraps


def admin_required(view_func):
    """Decorator untuk memastikan user adalah admin (is_staff=True)"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login_admin')
        if not request.user.is_staff:
            messages.error(request, 'Anda tidak memiliki akses ke halaman admin!')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper


def pengunjung_required(view_func):
    """Decorator untuk memastikan user adalah pengunjung (is_staff=False)"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login_pengunjung')
        if request.user.is_staff:
            messages.error(request, 'Silakan gunakan halaman admin!')
            return redirect('admin_dashboard')
        return view_func(request, *args, **kwargs)
    return wrapper
