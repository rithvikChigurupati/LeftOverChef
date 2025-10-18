from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.contrib.auth.models import User
from auth.models import UserProfile


class MySocialAccountAdapter(DefaultSocialAccountAdapter):
    """
    Custom social account adapter to handle automatic username generation
    and skip the signup form for social logins
    """

    def populate_user(self, request, sociallogin, data):
        """
        Populate user information from social account data
        Automatically generates username from email to skip signup form
        """
        user = super().populate_user(request, sociallogin, data)

        # Auto-generate username from email if not provided
        if not user.username:
            email = data.get("email", "")
            if email:
                # Extract username part from email (before @)
                base_username = email.split("@")[0]
                # Remove any special characters and convert to lowercase
                base_username = "".join(
                    c for c in base_username if c.isalnum() or c in ["_", "-"]
                )
                base_username = base_username.lower()

                # Ensure username is unique
                username = base_username
                counter = 1
                while User.objects.filter(username=username).exists():
                    username = f"{base_username}{counter}"
                    counter += 1

                user.username = username
            else:
                # Fallback to provider + uid if no email
                user.username = (
                    f"{sociallogin.account.provider}_{sociallogin.account.uid}"
                )

        return user

    def save_user(self, request, sociallogin, form=None):
        """
        Save the user and create associated UserProfile
        """
        # Save the user first using the parent method
        user = super().save_user(request, sociallogin, form)

        # Create UserProfile if it doesn't exist
        if not hasattr(user, "profile"):
            UserProfile.objects.create(user=user, role="user")

        return user

    def is_auto_signup_allowed(self, request, sociallogin):
        """
        Always allow auto signup for social accounts
        This skips the signup form
        """
        return True
