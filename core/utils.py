import boto3
import os
from django.conf import settings
from django.core.files.uploadedfile import InMemoryUploadedFile
import uuid
from datetime import datetime, timedelta
from django.utils import timezone
from .models import FoodEntry, MessageEntry
import re


def upload_image_to_s3(image_file, folder="food-images"):
    """
    Upload an image file to AWS S3 and return the public URL.

    Args:
        image_file: The uploaded file from Django form
        folder: The folder name in S3 bucket (default: 'food-images')

    Returns:
        str: The public URL of the uploaded image, or None if upload fails
    """
    try:
        # Initialize S3 client
        s3_client = boto3.client(
            "s3",
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_S3_REGION_NAME,
        )

        # Generate unique filename
        if not image_file.name:
            # Fallback if name is None
            file_extension = ".jpg"  # Default to jpg
        else:
            file_extension = os.path.splitext(image_file.name)[1]
            if not file_extension:
                file_extension = ".jpg"  # Default if no extension

        unique_filename = f"{uuid.uuid4()}{file_extension}"

        # Create S3 key (path)
        s3_key = f"{folder}/{unique_filename}"

        # Determine content type with fallback
        content_type = image_file.content_type
        if not content_type:
            # Fallback based on file extension
            if file_extension.lower() in [".jpg", ".jpeg"]:
                content_type = "image/jpeg"
            elif file_extension.lower() == ".png":
                content_type = "image/png"
            elif file_extension.lower() == ".gif":
                content_type = "image/gif"
            elif file_extension.lower() == ".webp":
                content_type = "image/webp"
            else:
                content_type = "application/octet-stream"

        # Upload file to S3
        s3_client.upload_fileobj(
            image_file,
            settings.AWS_STORAGE_BUCKET_NAME,
            s3_key,
            ExtraArgs={"ContentType": content_type},
        )

        # Return the public URL
        return f"https://{settings.AWS_S3_CUSTOM_DOMAIN}/{s3_key}"

    except Exception as e:
        print(f"Error uploading image to S3: {str(e)}")
        return None


def delete_image_from_s3(image_url):
    """
    Delete an image from AWS S3.

    Args:
        image_url: The URL of the image to delete

    Returns:
        bool: True if deletion successful, False otherwise
    """
    try:
        # Extract the S3 key from the URL
        if not image_url or not settings.AWS_S3_CUSTOM_DOMAIN in image_url:
            return False

        s3_key = image_url.split(f"{settings.AWS_S3_CUSTOM_DOMAIN}/")[-1]

        # Initialize S3 client
        s3_client = boto3.client(
            "s3",
            aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
            region_name=settings.AWS_S3_REGION_NAME,
        )

        # Delete the file
        s3_client.delete_object(Bucket=settings.AWS_STORAGE_BUCKET_NAME, Key=s3_key)

        return True

    except Exception as e:
        print(f"Error deleting image from S3: {str(e)}")
        return False


def check_and_notify_expiring_ingredients(user=None, days_threshold=3):
    """
    Check for ingredients that are about to expire and send notification messages.
    
    Args:
        user: Specific user to check (if None, checks all users)
        days_threshold: Number of days before expiration to notify (default: 3)
    
    Returns:
        dict: Summary of notifications sent
    """
    from django.contrib.auth.models import User as DjangoUser
    
    now = timezone.now()
    expiration_cutoff = now + timedelta(days=days_threshold)
    
    # Get users to check
    if user:
        users_to_check = [user]
    else:
        users_to_check = DjangoUser.objects.all()
    
    notifications_sent = 0
    users_notified = []
    
    for user_obj in users_to_check:
        # Get ingredients expiring within the threshold
        expiring_ingredients = FoodEntry.objects.filter(
            user=user_obj,
            expire_date__lte=expiration_cutoff,
            expire_date__gte=now  # Not already expired
        ).order_by('expire_date')
        
        if expiring_ingredients.exists():
            # Create notification message
            conversation_id = f"system_expiring_{user_obj.id}"
            
            # Build message content
            ingredient_list = []
            for ingredient in expiring_ingredients:
                days_left = (ingredient.expire_date - now).days
                if days_left < 0:
                    status = "EXPIRED"
                elif days_left == 0:
                    status = "expires TODAY"
                elif days_left == 1:
                    status = "expires TOMORROW"
                else:
                    status = f"expires in {days_left} days"
                
                ingredient_list.append(f"• {ingredient.name} ({ingredient.size}) - {status}")
            
            if len(ingredient_list) == 1:
                message_content = f"⚠️ Ingredient Expiration Alert\n\nYou have 1 ingredient that's about to expire:\n\n" + "\n".join(ingredient_list)
            else:
                message_content = f"⚠️ Ingredient Expiration Alert\n\nYou have {len(ingredient_list)} ingredients that are about to expire:\n\n" + "\n".join(ingredient_list)
            
            message_content += f"\n\nVisit your pantry to manage these ingredients before they expire!"
            
            # Check if there's already a recent notification for this user
            existing_notification = MessageEntry.objects.filter(
                conversation_id=conversation_id,
                sender=user_obj
            ).order_by('-created_at').first()
            
            # Get current expiring ingredient IDs
            current_ingredient_ids = set(expiring_ingredients.values_list('id', flat=True))
            
            # Determine if we should update/create notification
            should_update = True
            
            if existing_notification:
                time_since_last = now - existing_notification.created_at
                
                # If notification is very recent (less than 1 hour), check if list changed
                if time_since_last < timedelta(hours=1):
                    # Try to extract ingredient IDs from existing message content
                    # Look for ingredient names in the message to determine if list changed
                    existing_content = existing_notification.content
                    existing_ingredient_names = set()
                    
                    # Extract ingredient names from message (format: "• {name} ({size})")
                    matches = re.findall(r'•\s+([^(]+)\s+\(', existing_content)
                    existing_ingredient_names = {name.strip() for name in matches}
                    
                    # Get current ingredient names
                    current_ingredient_names = {ing.name for ing in expiring_ingredients}
                    
                    # If the ingredient names are the same, don't update (avoid spam)
                    if existing_ingredient_names == current_ingredient_names:
                        should_update = False
            
            if should_update:
                # Create or update the notification message
                if existing_notification and (now - existing_notification.created_at) < timedelta(hours=24):
                    # Update existing message
                    existing_notification.content = message_content
                    existing_notification.save()
                    # Mark as unread so user sees the update
                    existing_notification.is_read.remove(user_obj)
                    message = existing_notification
                else:
                    # Create new message
                    message = MessageEntry.objects.create(
                        sender=user_obj,
                        content=message_content,
                        conversation_id=conversation_id,
                        is_group=False
                    )
                    message.participants.add(user_obj)
                
                notifications_sent += 1
                users_notified.append(user_obj.username)
    
    return {
        'notifications_sent': notifications_sent,
        'users_notified': users_notified
    }
