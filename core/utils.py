import boto3
import os
from django.conf import settings
from django.core.files.uploadedfile import InMemoryUploadedFile
import uuid
from datetime import datetime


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
