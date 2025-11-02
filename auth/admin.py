from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile


class UserProfileInline(admin.StackedInline):
    """
    Inline admin for UserProfile
    """

    model = UserProfile
    can_delete = False
    verbose_name_plural = "Profile"


# Unregister the default User admin and register our custom one
admin.site.unregister(User)


class UserAdmin(BaseUserAdmin):
    """
    Custom User admin with UserProfile inline
    """

    inlines = (UserProfileInline,)


admin.site.register(User, UserAdmin)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """
    Admin for UserProfile model
    """

    list_display = ("user", "role", "image_visibility", "has_profile_image", "is_custom_admin")
    list_filter = ("role", "image_visibility")
    search_fields = ("user__username", "user__email", "role")
    readonly_fields = ("user", "profile_image_preview")

    def has_profile_image(self, obj):
        """Check if user has a profile image"""
        return bool(obj.profile_image_url)
    has_profile_image.boolean = True
    has_profile_image.short_description = "Has Image"

    def profile_image_preview(self, obj):
        """Display profile image preview in admin"""
        if obj.profile_image_url:
            from django.utils.html import format_html
            return format_html(
                '<img src="{}" style="width: 100px; height: 100px; border-radius: 50%; object-fit: cover;" />',
                obj.profile_image_url
            )
        return "No image"
    profile_image_preview.short_description = "Image Preview"

    def get_readonly_fields(self, request, obj=None):
        if obj:  # editing an existing object
            return self.readonly_fields + ("user",)
        return self.readonly_fields
