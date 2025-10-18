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

    list_display = ("user", "role", "is_custom_admin")
    list_filter = ("role",)
    search_fields = ("user__username", "user__email", "role")
    readonly_fields = ("user",)

    def get_readonly_fields(self, request, obj=None):
        if obj:  # editing an existing object
            return self.readonly_fields + ("user",)
        return self.readonly_fields
