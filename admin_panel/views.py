from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from auth.models import UserProfile
from core.models import FoodEntry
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

    # Calculate statistics
    total_entries = food_entries.count()
    expired_entries = 0
    expiring_soon = 0

    for entry in food_entries:
        days_until_expiry = (
            entry.expire_date - datetime.now(entry.expire_date.tzinfo)
        ).days
        if days_until_expiry < 0:
            expired_entries += 1
        elif days_until_expiry <= 3:
            expiring_soon += 1

    context = {
        "food_entries": food_entries,
        "total_entries": total_entries,
        "expired_entries": expired_entries,
        "expiring_soon": expiring_soon,
        "now": timezone.now(),
    }

    return render(request, "admin_panel/food_entries.html", context)


@login_required
@admin_required
@require_http_methods(["POST"])
def edit_food_entry(request, entry_id):
    """
    Admin endpoint to edit a food entry
    """
    entry = get_object_or_404(FoodEntry, id=entry_id)

    try:
        data = json.loads(request.body)

        # Update fields if provided
        if "name" in data:
            entry.name = data["name"]
        if "size" in data:
            entry.size = data["size"]
        if "tags" in data:
            entry.tags = data["tags"]
        if "expire_date" in data:
            entry.expire_date = data["expire_date"]

        entry.save()

        return JsonResponse(
            {
                "success": True,
                "message": "Food entry updated successfully",
                "entry": {
                    "id": entry.id,
                    "name": entry.name,
                    "size": entry.size,
                    "tags": entry.tags,
                    "expire_date": entry.expire_date.isoformat(),
                    "user": entry.user.username,
                },
            }
        )
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=400)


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
