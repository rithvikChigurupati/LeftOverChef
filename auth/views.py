from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import UserProfile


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

        print(User.objects.all())

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return render(request, "auth/register.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return render(request, "auth/register.html")

        user = User.objects.create_user(
            username=username, email=email, password=password
        )

        # Create UserProfile for the new user
        UserProfile.objects.create(user=user, role="user")

        login(request, user, backend="django.contrib.auth.backends.ModelBackend")
        messages.success(request, "Account created successfully!")
        return redirect("core:pantry")

    return render(request, "auth/register.html")


@login_required
def profile_view(request):
    return render(request, 'auth/profile.html', {'user': request.user})

@login_required
def settings_view(request):
    if request.method == 'POST':
        # Handle form submissions here
        messages.success(request, 'Settings updated successfully!')
        return redirect('auth:settings')
    
    return render(request, 'auth/settings.html', {'user': request.user})
