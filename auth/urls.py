from django.urls import path
from . import views

app_name = "auth"

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),
    path("profile/", views.profile_view, name="profile"),
    path("profile/<int:user_id>/", views.profile_view, name="profile_user"),
    path("settings/", views.settings_view, name="settings"),
    path("delete-profile-image/", views.delete_profile_image, name="delete_profile_image"),
    path("delete/", views.delete_account, name="delete_account"),
    path("onboarding/", views.onboarding_view, name="onboarding"),
]
