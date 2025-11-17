from django.db import models
from django.contrib.auth.models import User
import uuid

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
    
    @classmethod
    def search_by_tag(cls, tag):
        """
        Search FoodEntry instances by tag.
        Satisfies User Story: As a student, I should be able to search for
        appropriate things per my project domain because I want to discover
        ways to participate.

        Args:
            tag (str): The tag to search for

        Returns:
            List: FoodEntry instances that contain the specified tag
        """
        # Use Python filtering for SQLite compatibility
        all_entries = cls.objects.all()
        return [entry for entry in all_entries if tag in entry.tags]

    class Meta:
        indexes = [
            models.Index(fields=["expire_date"]),
        ]
        ordering = ["-updated_at"]

class MessageEntry(models.Model):
    """
    Simplified message model matching FoodEntry's logic flow.
    
    User Stories Satisfied:
    1. Send direct messages to coordinate meetups/ask questions
    2. Receive message notifications (via is_read tracking)
    3. Create group conversations for sustainability teams
    """
    sender = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name="messages_sent",
        help_text="User who sent this message"
    )
    participants = models.ManyToManyField(
        User, 
        related_name="message_participants",
        help_text="All users in this conversation (including sender)"
    )
    content = models.TextField(max_length=5000)
    conversation_id = models.CharField(
        max_length=255, 
        db_index=True, 
        help_text="Unique identifier for conversation thread"
    )
    is_group = models.BooleanField(
        default=False, 
        help_text="True for group conversations, False for direct messages"
    )
    is_read = models.ManyToManyField(
        User, 
        related_name="read_messages", 
        blank=True,
        help_text="Users who have read this message (for notifications)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        participant_list = list(self.participants.all()[:2])
        participants_str = ", ".join([user.username for user in participant_list])
        if self.participants.count() > 2:
            participants_str += "..."
        return f"{self.sender.username} to {participants_str}"

    class Meta:
        indexes = [
            models.Index(fields=["conversation_id"]),
            models.Index(fields=["sender"]),
            models.Index(fields=["created_at"]),
            models.Index(fields=["is_group"]),
        ]
        ordering = ["-updated_at"]

    # Helper methods (similar to how FoodEntry might have helper methods)
    def mark_as_read(self, user):
        """Mark message as read by specific user"""
        if user in self.participants.all() and user not in self.is_read.all():
            self.is_read.add(user)

    def is_read_by(self, user):
        """Check if user has read this message"""
        return user in self.is_read.all()

    # Class methods for common operations (like FoodEntry.objects.filter patterns)
    @classmethod
    def create_direct_message(cls, sender, recipient, content):
        """
        Create a 1-on-1 direct message.
        Satisfies User Story 1: Send direct messages to coordinate meetups/ask questions.
        """
        # Generate consistent conversation_id
        user_ids = sorted([sender.id, recipient.id])
        conversation_id = f"dm_{user_ids[0]}_{user_ids[1]}"
        
        # Create message
        message = cls.objects.create(
            sender=sender,
            content=content,
            conversation_id=conversation_id,
            is_group=False
        )
        
        # Add both users as participants
        message.participants.add(sender, recipient)
        
        return message

    @classmethod
    def create_group_message(cls, sender, participant_list, content, conversation_id=None):
        """
        Create a group message.
        Satisfies User Story 3: Create group conversations for small teams.
        """
        if conversation_id is None:
            conversation_id = f"group_{uuid.uuid4().hex[:12]}"
        
        # Create message
        message = cls.objects.create(
            sender=sender,
            content=content,
            conversation_id=conversation_id,
            is_group=True
        )
        
        # Add sender and all participants
        all_participants = [sender] + participant_list
        message.participants.add(*all_participants)
        
        return message

    @classmethod
    def get_user_messages(cls, user):
        """Get all messages for a user (like FoodEntry.objects.filter(user=...))"""
        return cls.objects.filter(participants=user)

    @classmethod
    def get_conversation(cls, conversation_id):
        """Get all messages in a conversation"""
        return cls.objects.filter(conversation_id=conversation_id)

    @classmethod
    def get_unread_count(cls, user):
        """
        Get count of unread messages for notification badge.
        Satisfies User Story 2: Receive message notifications in-app.
        Includes system notifications (expiration alerts) even if sent by the user.
        """
        # Regular messages (exclude messages sent by user)
        regular_unread = cls.objects.filter(
            participants=user
        ).exclude(
            is_read=user
        ).exclude(
            sender=user
        )

        # System notifications (include even if sent by user, if conversation_id starts with "system_")
        system_unread = cls.objects.filter(
            participants=user,
            conversation_id__startswith="system_"
        ).exclude(
            is_read=user
        )

        # Combine both queries
        return (regular_unread | system_unread).distinct().count()


class Recipe(models.Model):
    """
    Recipe model for storing cooking recipes.
    """
    name = models.CharField(max_length=255)
    ingredients = models.JSONField(
        default=list,
        help_text="List of ingredient names"
    )
    quantity = models.JSONField(
        default=list,
        help_text="List of quantities matching ingredients by index"
    )
    instructions = models.TextField(help_text="Cooking instructions")
    image_url = models.URLField(
        blank=True,
        null=True,
        help_text="URL of the recipe image"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.name}"

    class Meta:
        ordering = ["-updated_at"]

