from django.core.management.base import BaseCommand
from core.utils import check_and_notify_expiring_ingredients


class Command(BaseCommand):
    help = "Check for ingredients that are about to expire and send notification messages"

    def add_arguments(self, parser):
        parser.add_argument(
            "--days",
            type=int,
            default=3,
            help="Number of days before expiration to notify (default: 3)",
        )
        parser.add_argument(
            "--user-id",
            type=int,
            default=None,
            help="Check specific user by ID (if not provided, checks all users)",
        )

    def handle(self, *args, **options):
        days_threshold = options["days"]
        user_id = options.get("user_id")
        
        if user_id:
            from django.contrib.auth.models import User
            try:
                user = User.objects.get(id=user_id)
                result = check_and_notify_expiring_ingredients(
                    user=user, days_threshold=days_threshold
                )
            except User.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(f"User with ID {user_id} not found")
                )
                return
        else:
            result = check_and_notify_expiring_ingredients(
                days_threshold=days_threshold
            )
        
        if result["notifications_sent"] > 0:
            self.stdout.write(
                self.style.SUCCESS(
                    f"Sent {result['notifications_sent']} expiration notification(s) to: {', '.join(result['users_notified'])}"
                )
            )
        else:
            self.stdout.write(
                self.style.SUCCESS("No expiring ingredients found. No notifications sent.")
            )

