from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from auth.models import UserProfile
from core.models import FoodEntry, MessageEntry
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import json
from datetime import datetime
from django.utils import timezone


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


@login_required
@admin_required
def food_entries_view(request):
    """
    Admin view showing all food entries from all users
    """
    food_entries = (
        FoodEntry.objects.select_related("user").all().order_by("-created_at")
    )

    context = {
        "food_entries": food_entries,
        "total_entries": food_entries.count(),
    }

    return render(request, "admin_panel/food_entries.html", context)


@login_required
@admin_required
@require_http_methods(["DELETE"])
def delete_food_entry(request, entry_id):
    """
    Admin endpoint to delete a food entry
    """
    entry = get_object_or_404(FoodEntry, id=entry_id)

    try:
        entry_name = entry.name
        entry.delete()

        return JsonResponse(
            {
                "success": True,
                "message": f"Food entry '{entry_name}' deleted successfully",
            }
        )
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=400)


@login_required
@admin_required
def messages_view(request):
    """
    Admin view showing all messages from all users
    """
    messages = (
        MessageEntry.objects.select_related("sender")
        .all()
        .order_by("-created_at")
    )

    context = {
        "messages": messages,
        "total_messages": messages.count(),
    }

    return render(request, "admin_panel/messages.html", context)


@login_required
@admin_required
@require_http_methods(["DELETE"])
def delete_message(request, message_id):
    """
    Admin endpoint to delete an inappropriate message
    """
    message = get_object_or_404(MessageEntry, id=message_id)

    try:
        sender_username = message.sender.username
        message_preview = (
            message.content[:50] + "..." if len(message.content) > 50 else message.content
        )
        message.delete()

        return JsonResponse(
            {
                "success": True,
                "message": f"Message from {sender_username} deleted successfully",
            }
        )
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=400)
