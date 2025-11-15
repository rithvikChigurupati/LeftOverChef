from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    """
    Extends Django's built-in User model with a custom Role field.
    """
    has_completed_onboarding = models.BooleanField(default=False)


    ROLE_CHOICES = [
        ("user", "User"),
        ("admin", "Admin"),
    ]

    VISIBILITY_CHOICES = [
        ("public", "Public"),
        ("private", "Private"),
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

    profile_image_url = models.URLField(
        blank=True,
        null=True,
        help_text="URL of the profile image stored in S3",
    )

    image_visibility = models.CharField(
        max_length=10,
        choices=VISIBILITY_CHOICES,
        default="public",
        help_text="Visibility of profile image: Public or Private",
    )

    #Sprint 5 Feature Change
    nickname = models.CharField(
    max_length=100,
    blank=True,
    null=True,
    help_text="Optional nickname/handle to display instead of Google Account name",
    )

    short_bio = models.TextField(
        max_length=500,
        blank=True,
        null=True,
        help_text="A short bio or description about the user",
    )

    sustainability_interests = models.TextField(
        max_length=500,
        blank=True,
        null=True,
        help_text="User's sustainability interests or goals",
    )

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"

    @property
    def is_custom_admin(self):
        """Check if user has custom admin role (not Django superuser)."""
        return self.role == "admin"
    
    @property
    def display_name(self):
        """Return nickname if set, otherwise return Google Account name (first_name or username)."""
        if self.nickname:
            return self.nickname
        return self.user.first_name or self.user.username

    class Meta:
        db_table = "auth_userprofile"


class UserSettings(models.Model):
    """
    Stores user preferences and notification settings.
    """

    profile = models.OneToOneField(
        UserProfile,
        on_delete=models.CASCADE,
        related_name="settings",
    )

    # Account info
    full_name = models.CharField(max_length=100, blank=True)
    cooking_skill = models.CharField(max_length=20, default="intermediate")
    max_cooking_time = models.IntegerField(default=60)

    # Preferences
    vegetarian = models.BooleanField(default=False)
    vegan = models.BooleanField(default=False)
    gluten_free = models.BooleanField(default=False)
    dairy_free = models.BooleanField(default=False)
    nut_free = models.BooleanField(default=False)
    nutritional_info = models.BooleanField(default=False)
    sustainability = models.BooleanField(default=False)

    # Notifications
    expiration_reminders = models.BooleanField(default=True)
    recipe_suggestions = models.BooleanField(default=True)
    weekly_summary = models.BooleanField(default=False)
    achievement_notifications = models.BooleanField(default=True)
    reminder_time = models.CharField(max_length=20, default="morning")

    def __str__(self):
        return f"Settings for {self.profile.user.username}"

    class Meta:
        db_table = "auth_usersettings"
