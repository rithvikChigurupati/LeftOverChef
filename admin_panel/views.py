from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from auth.models import UserProfile


def admin_required(view_func):
    """
    Decorator to check if user has admin role
    """

    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("auth:login")

        try:
            if not request.user.profile.is_custom_admin:
                return redirect("core:pantry")
        except AttributeError:
            return redirect("core:pantry")

        return view_func(request, *args, **kwargs)

    return wrapper


@login_required
@admin_required
def dashboard_view(request):
    """
    Admin dashboard showing all users and their profiles
    """
    users = User.objects.select_related("profile").all().order_by("-date_joined")

    context = {
        "users": users,
        "total_users": users.count(),
        "admin_users": users.filter(profile__role="admin").count(),
        "regular_users": users.filter(profile__role="user").count(),
    }

    return render(request, "admin_panel/dashboard.html", context)
