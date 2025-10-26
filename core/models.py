from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class FoodEntry(models.Model):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="food_entries"
    )
    name = models.CharField(max_length=255)
    size = models.CharField(max_length=100)
    tags = models.JSONField(default=list, blank=True)
    expire_date = models.DateTimeField()
    image_url = models.URLField(
        blank=True, null=True, help_text="URL of the uploaded image"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.size})"

    class Meta:
        indexes = [
            models.Index(fields=["expire_date"]),
        ]
        ordering = ["-updated_at"]
