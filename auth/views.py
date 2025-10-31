from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import UserProfile, UserSettings


# ---------- AUTHENTICATION VIEWS ---------- #

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if username and password:
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user, backend="django.contrib.auth.backends.ModelBackend")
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

        user = User.objects.create_user(username=username, email=email, password=password)
        profile = UserProfile.objects.create(user=user, role="user")
        UserSettings.objects.create(profile=profile)  # Initialize settings

        login(request, user, backend="django.contrib.auth.backends.ModelBackend")
        messages.success(request, "Account created successfully!")
        return redirect("core:pantry")

    return render(request, "auth/register.html")


# ---------- PROFILE & SETTINGS ---------- #

@login_required
def profile_view(request):
    return render(request, "auth/profile.html", {"user": request.user})


@login_required
def settings_view(request):
    profile = request.user.profile
    settings, _ = UserSettings.objects.get_or_create(profile=profile)

    if request.method == "POST":
        # --- Account Info ---
        settings.full_name = request.POST.get("full_name", "")
        request.user.email = request.POST.get("email", request.user.email)
        new_password = request.POST.get("password")
        if new_password:
            request.user.set_password(new_password)
        request.user.save()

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
        settings.achievement_notifications = request.POST.get("achievement_notifications") == "on"
        settings.reminder_time = request.POST.get("reminder_time", "morning")

        settings.save()
        messages.success(request, "Settings updated successfully!")
        return redirect("auth:settings")

    return render(request, "auth/settings.html", {"user": request.user, "settings": settings})


@login_required
def delete_account(request):
    if request.method == "POST":
        user = request.user
        logout(request)
        user.delete()
        messages.success(request, "Your account has been deleted.")
        return redirect("auth:login")

    return render(request, "auth/delete_confirm.html")
