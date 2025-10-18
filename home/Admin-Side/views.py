from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import User
from django.contrib import messages

@login_required
def admin_user_list(request):
    if not request.user.is_admin_user():
        messages.error(request, "You are not authorized to access this page.")
        return redirect("auth:profile")
    
    users = User.objects.all()
    return render(request, "admin/user_list.html", {"users": users})

@login_required
def update_user_role(request, user_id):
    if not request.user.is_admin_user():
        messages.error(request, "You are not authorized to access this page.")
        return redirect("auth:profile")

    if request.method == "POST":
        new_role = request.POST.get("role")
        user = User.objects.get(id=user_id)
        if new_role in dict(User.ROLE_CHOICES):
            user.role = new_role
            user.save()
            messages.success(request, f"{user.username}'s role updated to {new_role}")
        else:
            messages.error(request, "Invalid role selected.")
        return redirect("admin:user_list")
