from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    """
    User Profile model with Role field extending Django's built-in User
    """

    ROLE_CHOICES = [
        ("user", "User"),
        ("admin", "Admin"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
        help_text="The user this profile belongs to",
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default="user",
        help_text="User role: User or Admin",
    )

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"

    @property
    def is_custom_admin(self):
        """Check if user has custom admin role (not Django superuser)"""
        return self.role == "admin"

    class Meta:
        db_table = "auth_userprofile"
