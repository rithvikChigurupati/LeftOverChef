from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import UserProfile, UserSettings
from core.utils import upload_image_to_s3, delete_image_from_s3
from core.models import FoodEntry, MessageEntry


# ---------- AUTHENTICATION VIEWS ---------- #


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(
                    request, user, backend="django.contrib.auth.backends.ModelBackend"
                )

                messages.success(request, "Successfully logged in!")
                return redirect("core:pantry")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Please fill in all fields.")

    return render(request, "auth/login.html")


def logout_view(request):
    logout(request)
    messages.success(request, "Successfully logged out!")
    return redirect("auth:login")


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, "auth/register.html")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return render(request, "auth/register.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return render(request, "auth/register.html")

        user = User.objects.create_user(
            username=username, email=email, password=password
        )
        profile = UserProfile.objects.create(user=user, role="user")
        UserSettings.objects.create(profile=profile)

        login(request, user, backend="django.contrib.auth.backends.ModelBackend")
        messages.success(request, "Account created successfully!")

        # 🔹 Send new user to onboarding
        return redirect("auth:onboarding")

    return render(request, "auth/register.html")


# ---------- PROFILE & SETTINGS ---------- #


@login_required
def profile_view(request, user_id=None):
    """
    Display user profile.
    If user_id is provided, show that user's profile (respecting visibility settings).
    Otherwise, show the logged-in user's own profile.
    """
    if user_id:
        # Viewing another user's profile
        try:
            viewed_user = User.objects.get(id=user_id)
            is_own_profile = False
        except User.DoesNotExist:
            messages.error(request, "User not found.")
            return redirect("core:pantry")
    else:
        # Viewing own profile
        viewed_user = request.user
        is_own_profile = True

    # Determine if profile image should be shown
    show_profile_image = True
    if hasattr(viewed_user, "profile") and viewed_user.profile.profile_image_url:
        # If private and not own profile, hide image
        if viewed_user.profile.image_visibility == "private" and not is_own_profile:
            show_profile_image = False

    # Fetch recent activities (last 10 items)
    recent_activities = []

    # Get recent food entries (last 5)
    recent_food_entries = FoodEntry.objects.filter(user=viewed_user).order_by(
        "-created_at"
    )[:5]
    for entry in recent_food_entries:
        recent_activities.append(
            {
                "type": "food_entry",
                "icon": "fa-utensils",
                "text": f"Added {entry.name} ({entry.size}) to pantry",
                "time": entry.created_at,
                "url": None,  # Could link to pantry view
            }
        )

    # Get recent messages sent (last 5)
    recent_messages = MessageEntry.objects.filter(sender=viewed_user).order_by(
        "-created_at"
    )[:5]
    for message in recent_messages:
        # Get recipient names (excluding sender)
        recipients = message.participants.exclude(id=viewed_user.id)[:2]
        recipient_names = ", ".join([r.username for r in recipients])
        if message.participants.exclude(id=viewed_user.id).count() > 2:
            recipient_names += "..."

        activity_text = "Sent a message"
        if message.is_group:
            activity_text += " to group"
        elif recipient_names:
            activity_text += f" to {recipient_names}"

        recent_activities.append(
            {
                "type": "message",
                "icon": "fa-envelope",
                "text": activity_text,
                "time": message.created_at,
                "url": None,  # Could link to conversation
            }
        )

    # Sort all activities by time (most recent first) and take top 10
    recent_activities.sort(key=lambda x: x["time"], reverse=True)
    recent_activities = recent_activities[:10]

    context = {
        "user": viewed_user,
        "is_own_profile": is_own_profile,
        "show_profile_image": show_profile_image,
        "recent_activities": recent_activities,
    }

    return render(request, "auth/profile.html", context)


@login_required
def settings_view(request):
    profile = request.user.profile
    settings, _ = UserSettings.objects.get_or_create(profile=profile)

    if request.method == "POST":
        # --- Profile Image Upload ---
        if "profile_image" in request.FILES:
            image_file = request.FILES["profile_image"]
            # Delete old image if exists
            if profile.profile_image_url:
                delete_image_from_s3(profile.profile_image_url)
            # Upload new image
            image_url = upload_image_to_s3(image_file, folder="profile-images")
            if image_url:
                profile.profile_image_url = image_url

        # --- Profile Image Visibility ---
        profile.image_visibility = request.POST.get("image_visibility", "public")
        profile.save()

        # --- Nickname ---
        profile.nickname = request.POST.get("nickname", "")
        profile.short_bio = request.POST.get("short_bio", "")
        profile.sustainability_interests = request.POST.get(
            "sustainability_interests", ""
        )
        profile.save()

        # --- Account Info ---
        settings.full_name = request.POST.get("full_name", "")
        """
        request.user.email = request.POST.get("email", request.user.email)
        new_password = request.POST.get("password")
        if new_password:
            request.user.set_password(new_password)
        request.user.save()
        """

        # --- Preferences ---
        settings.vegetarian = "vegetarian" in request.POST
        settings.vegan = "vegan" in request.POST
        settings.gluten_free = "gluten_free" in request.POST
        settings.dairy_free = "dairy_free" in request.POST
        settings.nut_free = "nut_free" in request.POST
        settings.cooking_skill = request.POST.get("cooking_skill", "intermediate")
        settings.max_cooking_time = request.POST.get("max_cooking_time", 60)
        settings.nutritional_info = request.POST.get("nutritional_info") == "on"
        settings.sustainability = request.POST.get("sustainability") == "on"

        # --- Notifications ---
        settings.expiration_reminders = request.POST.get("expiration_reminders") == "on"
        settings.recipe_suggestions = request.POST.get("recipe_suggestions") == "on"
        settings.weekly_summary = request.POST.get("weekly_summary") == "on"
        settings.achievement_notifications = (
            request.POST.get("achievement_notifications") == "on"
        )
        settings.reminder_time = request.POST.get("reminder_time", "morning")

        settings.save()
        return redirect("auth:settings")

    return render(
        request, "auth/settings.html", {"user": request.user, "settings": settings}
    )


@login_required
def delete_profile_image(request):
    if request.method == "POST":
        profile = request.user.profile
        if profile.profile_image_url:
            # Delete from S3
            delete_image_from_s3(profile.profile_image_url)
            # Clear the URL from database
            profile.profile_image_url = None
            profile.save()
            messages.success(request, "Profile image deleted successfully!")
        else:
            messages.info(request, "No profile image to delete.")
        return redirect("auth:settings")
    return redirect("auth:settings")


@login_required
def delete_account(request):
    if request.method == "POST":
        user = request.user
        # Delete profile image from S3 before deleting account
        if hasattr(user, "profile") and user.profile.profile_image_url:
            delete_image_from_s3(user.profile.profile_image_url)
        logout(request)
        user.delete()
        messages.success(request, "Your account has been deleted.")
        return redirect("auth:login")

    return render(request, "auth/delete_confirm.html")


@login_required
def onboarding_view(request):
    profile = request.user.profile
    settings, _ = UserSettings.objects.get_or_create(profile=profile)

    if request.method == "POST":
        # Collect first-time setup data
        settings.vegetarian = "vegetarian" in request.POST
        settings.vegan = "vegan" in request.POST
        settings.gluten_free = "gluten_free" in request.POST
        settings.sustainability = request.POST.get("sustainability") == "on"
        settings.save()
        profile.has_completed_onboarding = True
        profile.save()
        return redirect("core:pantry")

    return render(request, "auth/onboarding.html", {"settings": settings})
