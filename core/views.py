from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import ensure_csrf_cookie
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.utils import timezone
from .models import FoodEntry, MessageEntry, Recipe
from .utils import (
    upload_image_to_s3,
    delete_image_from_s3,
    check_and_notify_expiring_ingredients,
)
import json

# Create your views here.


# def dashboard(request):
#     return render(request, "dashboard.html")


def landing(request):
    return render(request, "landing.html")


@login_required
@ensure_csrf_cookie
def pantry(request):
    # Check for expiring ingredients and send notification
    check_and_notify_expiring_ingredients(user=request.user, days_threshold=3)

    # Get search query
    search_query = request.GET.get("search", "")
    tag_filter = request.GET.get("tag", "")

    # Get food entries for the current user only
    ingredients = FoodEntry.objects.filter(user=request.user)

    # Filter by search query if provided (search by name only)
    if search_query:
        ingredients = ingredients.filter(name__icontains=search_query)

    # Filter by tag if provided
    if tag_filter:
        # Use Python filtering for SQLite compatibility
        ingredients = [ing for ing in ingredients if tag_filter in ing.tags]

    # Calculate days until expiration for each ingredient
    now = timezone.now()
    ingredients_data = []
    for ingredient in ingredients:
        days_left = (ingredient.expire_date - now).days
        days_ago = abs(days_left) if days_left < 0 else None
        ingredients_data.append(
            {
                "id": ingredient.id,
                "name": ingredient.name,
                "size": ingredient.size,
                "tags": ingredient.tags,
                "category": ingredient.tags[0] if ingredient.tags else "Other",
                "expire_date": ingredient.expire_date,
                "days_left": days_left,
                "days_ago": days_ago,
                "image_url": ingredient.image_url,
            }
        )

    # Get expiring ingredients (3 days or less)
    expiring_ingredients = [ing for ing in ingredients_data if ing["days_left"] <= 3]

    # Define all available tags (always show these categories)
    available_tags = ["Protein", "Vegetables", "Fruits", "Dairy", "Grains", "Other"]

    # Get unique categories
    categories = set()
    for ing in ingredients_data:
        if ing["tags"]:
            categories.update(ing["tags"])

    # Calculate stats
    total_items = len(ingredients_data)
    expiring_count = len(expiring_ingredients)
    categories_count = len(categories)

    context = {
        "ingredients": ingredients_data,
        "expiring_ingredients": expiring_ingredients,
        "total_items": total_items,
        "expiring_count": expiring_count,
        "categories_count": categories_count,
        "search_query": search_query,
        "tag_filter": tag_filter,
        "available_tags": available_tags,
    }

    return render(request, "pantry.html", context)


@login_required
@require_http_methods(["POST"])
def add_ingredient(request):
    # try:
    image_url = None

    # Check if request contains files (multipart form data)
    if request.FILES:
        # Handle multipart form data with image upload
        name = request.POST.get("name")
        size = request.POST.get("size")
        tags = request.POST.getlist("tags") or [request.POST.get("category", "Other")]
        expire_date_str = request.POST.get("expire_date")
        image_file = request.FILES.get("image")

        if not all([name, size, expire_date_str]):
            return JsonResponse(
                {"success": False, "error": "Missing required fields"}, status=400
            )

        # Upload image to S3 if provided
        if image_file:
            image_url = upload_image_to_s3(image_file)
            if not image_url:
                return JsonResponse(
                    {"success": False, "error": "Failed to upload image"}, status=400
                )

        # Parse the expiration date
        from datetime import datetime

        expire_date = datetime.strptime(expire_date_str, "%Y-%m-%d")
        expire_date = timezone.make_aware(expire_date)

        # Create new ingredient
        ingredient = FoodEntry.objects.create(
            user=request.user,
            name=name,
            size=size,
            tags=tags,
            expire_date=expire_date,
            image_url=image_url,
        )

    else:
        # Handle JSON data (existing functionality)
        data = json.loads(request.body)

        # Parse the expiration date
        from datetime import datetime

        expire_date = datetime.strptime(data["expire_date"], "%Y-%m-%d")
        expire_date = timezone.make_aware(expire_date)

        # Create new ingredient
        ingredient = FoodEntry.objects.create(
            user=request.user,
            name=data["name"],
            size=data["size"],
            tags=data.get("tags", []),
            expire_date=expire_date,
            image_url=data.get("image_url"),
        )

    # Check for expiring ingredients and send notification after adding
    check_and_notify_expiring_ingredients(user=request.user, days_threshold=3)

    return JsonResponse(
        {
            "success": True,
            "id": ingredient.id,
            "message": "Ingredient added successfully",
        }
    )


# except Exception as e:
#     return JsonResponse({
#         'success': False,
#         'error': str(e)
#     }, status=400)


@login_required
@require_http_methods(["DELETE"])
def delete_ingredient(request, ingredient_id):
    try:
        ingredient = get_object_or_404(FoodEntry, id=ingredient_id, user=request.user)

        # Delete image from S3 if it exists
        if ingredient.image_url:
            delete_image_from_s3(ingredient.image_url)

        ingredient.delete()
        return JsonResponse(
            {"success": True, "message": "Ingredient deleted successfully"}
        )
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=400)


# Messaging Views
@login_required
@ensure_csrf_cookie
def messages_inbox(request):
    """Display inbox with all conversations for the current user"""
    user = request.user

    # Get all unique conversations for this user, with profile relationships loaded
    user_messages = (
        MessageEntry.get_user_messages(user)
        .select_related("sender__profile")
        .prefetch_related("participants__profile")
    )

    # Group by conversation_id and get the latest message for each
    conversations = {}
    for message in user_messages:
        conv_id = message.conversation_id
        if conv_id not in conversations:
            conversations[conv_id] = {
                "latest_message": message,
                "is_group": message.is_group,
                "unread_count": 0,
                "other_participants": [],
            }
        else:
            if message.updated_at > conversations[conv_id]["latest_message"].updated_at:
                conversations[conv_id]["latest_message"] = message

    # Get other participants and unread counts for each conversation
    conversation_list = []
    for conv_id, conv_data in conversations.items():
        latest_msg = conv_data["latest_message"]

        # Get all participants except current user
        all_participants = list(latest_msg.participants.all())
        other_participants = [p for p in all_participants if p.id != user.id]
        conv_data["other_participants"] = other_participants

        # Check if this is a system notification
        is_system_notification = conv_id.startswith("system_")

        # For group conversations, create a display name from participant display names
        if conv_data["is_group"]:
            participant_names = [
                (
                    p.profile.display_name
                    if hasattr(p, "profile") and p.profile
                    else p.username
                )
                for p in other_participants
            ]
            if len(participant_names) > 3:
                conv_data["display_name"] = (
                    ", ".join(participant_names[:3])
                    + f" +{len(participant_names) - 3} more"
                )
            else:
                conv_data["display_name"] = (
                    ", ".join(participant_names) if participant_names else "Group Chat"
                )
        elif is_system_notification:
            # System notifications (like expiration alerts)
            conv_data["display_name"] = "System Notifications"
        else:
            if other_participants:
                other_user = other_participants[0]
                conv_data["display_name"] = (
                    other_user.profile.display_name
                    if hasattr(other_user, "profile") and other_user.profile
                    else other_user.username
                )
            else:
                conv_data["display_name"] = "Leftover Chef"

        # Count unread messages in this conversation
        # For system notifications, include messages even if sent by user
        if is_system_notification:
            unread_messages = MessageEntry.objects.filter(
                conversation_id=conv_id, participants=user
            ).exclude(is_read=user)
        else:
            unread_messages = (
                MessageEntry.objects.filter(conversation_id=conv_id, participants=user)
                .exclude(is_read=user)
                .exclude(sender=user)
            )
        conv_data["unread_count"] = unread_messages.count()

        conversation_list.append(
            {
                "conversation_id": conv_id,
                "latest_message": latest_msg,
                "is_group": conv_data["is_group"],
                "is_system": is_system_notification,
                "other_participants": other_participants,
                "display_name": conv_data["display_name"],
                "unread_count": conv_data["unread_count"],
            }
        )

    # Sort by latest message timestamp (most recent first)
    conversation_list.sort(key=lambda x: x["latest_message"].updated_at, reverse=True)

    # Get unread count for navbar badge
    total_unread = MessageEntry.get_unread_count(user)

    context = {
        "conversations": conversation_list,
        "total_unread": total_unread,
    }

    return render(request, "core/messages_inbox.html", context)


@login_required
@ensure_csrf_cookie
def conversation_view(request, conversation_id):
    """Display messages in a specific conversation"""
    user = request.user

    # Verify user is a participant
    messages = MessageEntry.get_conversation(conversation_id)
    user_messages = messages.filter(participants=user)

    if not user_messages.exists():
        return redirect("core:messages_inbox")

    # Get all messages in this conversation, ordered by creation time
    conversation_messages = messages.order_by("created_at")

    # Get participants
    all_participants_list = []
    if conversation_messages.exists():
        first_message = conversation_messages.first()
        all_participants = list(first_message.participants.all())
        all_participants_list = all_participants
        other_participants = [p for p in all_participants if p.id != user.id]
        is_group = first_message.is_group
    else:
        other_participants = []
        all_participants_list = []
        is_group = False

    # Mark all messages in this conversation as read
    for message in messages.exclude(sender=user):
        message.mark_as_read(user)

    # Get unread count for navbar
    total_unread = MessageEntry.get_unread_count(user)

    # Prepare messages with read status for template
    messages_with_status = []
    for msg in conversation_messages:
        msg_data = {"message": msg, "is_read_by_recipient": False}
        if not is_group and msg.sender.id == user.id and other_participants:
            # For direct messages, check if the other participant has read it
            recipient = other_participants[0]
            msg_data["is_read_by_recipient"] = msg.is_read_by(recipient)
        messages_with_status.append(msg_data)

    context = {
        "conversation_id": conversation_id,
        "messages_with_status": messages_with_status,
        "messages": conversation_messages,  # Keep for backward compatibility
        "other_participants": other_participants,
        "all_participants": all_participants_list,
        "is_group": is_group,
        "total_unread": total_unread,
    }

    return render(request, "core/conversation.html", context)


@login_required
@require_http_methods(["POST"])
def send_message(request):
    """Send a message in a conversation"""
    try:
        data = json.loads(request.body)
        conversation_id = data.get("conversation_id")
        content = data.get("content", "").strip()

        if not content:
            return JsonResponse(
                {"success": False, "error": "Message content cannot be empty"},
                status=400,
            )

        if len(content) > 5000:
            return JsonResponse(
                {
                    "success": False,
                    "error": "Message is too long (max 5000 characters)",
                },
                status=400,
            )

        # Check if conversation exists and user is a participant
        if conversation_id:
            existing_messages = MessageEntry.objects.filter(
                conversation_id=conversation_id
            )
            if existing_messages.exists():
                # Verify user is participant
                user_messages = existing_messages.filter(participants=request.user)
                if not user_messages.exists():
                    return JsonResponse(
                        {
                            "success": False,
                            "error": "You are not a participant in this conversation",
                        },
                        status=403,
                    )

                # Get conversation details
                first_msg = existing_messages.first()
                is_group = first_msg.is_group

                # Create new message in existing conversation
                message = MessageEntry.objects.create(
                    sender=request.user,
                    content=content,
                    conversation_id=conversation_id,
                    is_group=is_group,
                )
                message.participants.set(first_msg.participants.all())

                return JsonResponse(
                    {
                        "success": True,
                        "message_id": message.id,
                        "content": message.content,
                        "sender": message.sender.username,
                        "created_at": message.created_at.isoformat(),
                    }
                )

        return JsonResponse(
            {"success": False, "error": "Invalid conversation"}, status=400
        )

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=400)


@login_required
@require_http_methods(["POST"])
def create_conversation(request):
    """Create a new conversation with another user"""
    try:
        data = json.loads(request.body)
        recipient_id = data.get("recipient_id")
        content = data.get("content", "").strip()

        if not recipient_id:
            return JsonResponse(
                {"success": False, "error": "Recipient is required"}, status=400
            )

        # Convert recipient_id to integer if it's a string
        try:
            recipient_id = int(recipient_id)
        except (ValueError, TypeError):
            return JsonResponse(
                {"success": False, "error": "Invalid recipient ID"}, status=400
            )

        if not content:
            return JsonResponse(
                {"success": False, "error": "Message content cannot be empty"},
                status=400,
            )

        recipient = get_object_or_404(User, id=recipient_id)

        if recipient.id == request.user.id:
            return JsonResponse(
                {"success": False, "error": "Cannot create conversation with yourself"},
                status=400,
            )

        # Create direct message
        message = MessageEntry.create_direct_message(
            sender=request.user, recipient=recipient, content=content
        )

        return JsonResponse(
            {
                "success": True,
                "conversation_id": message.conversation_id,
                "message_id": message.id,
            }
        )

    except json.JSONDecodeError as e:
        return JsonResponse(
            {"success": False, "error": "Invalid JSON data: " + str(e)}, status=400
        )
    except Exception as e:
        import traceback

        error_trace = traceback.format_exc()
        return JsonResponse({"success": False, "error": str(e)}, status=400)


@login_required
@require_http_methods(["POST"])
def create_group_conversation(request):
    """Create a new group conversation with multiple users"""
    try:
        data = json.loads(request.body)
        participant_ids = data.get("participant_ids", [])
        content = data.get("content", "").strip()

        if not participant_ids or len(participant_ids) == 0:
            return JsonResponse(
                {"success": False, "error": "At least one participant is required"},
                status=400,
            )

        if not content:
            return JsonResponse(
                {"success": False, "error": "Message content cannot be empty"},
                status=400,
            )

        # Convert participant_ids to integers and remove duplicates
        try:
            participant_ids = [int(pid) for pid in participant_ids]
            participant_ids = list(set(participant_ids))  # Remove duplicates
        except (ValueError, TypeError):
            return JsonResponse(
                {"success": False, "error": "Invalid participant IDs"}, status=400
            )

        # Remove current user from list if present
        participant_ids = [pid for pid in participant_ids if pid != request.user.id]

        if len(participant_ids) == 0:
            return JsonResponse(
                {
                    "success": False,
                    "error": "You must select at least one other participant",
                },
                status=400,
            )

        # Get user objects
        participants = User.objects.filter(id__in=participant_ids)
        if participants.count() != len(participant_ids):
            return JsonResponse(
                {"success": False, "error": "One or more participants not found"},
                status=400,
            )

        # Create group message
        message = MessageEntry.create_group_message(
            sender=request.user, participant_list=list(participants), content=content
        )

        return JsonResponse(
            {
                "success": True,
                "conversation_id": message.conversation_id,
                "message_id": message.id,
            }
        )

    except json.JSONDecodeError as e:
        return JsonResponse(
            {"success": False, "error": "Invalid JSON data: " + str(e)}, status=400
        )
    except Exception as e:
        import traceback

        error_trace = traceback.format_exc()
        return JsonResponse({"success": False, "error": str(e)}, status=400)


@login_required
@ensure_csrf_cookie
def new_message(request):
    """Page to start a new conversation"""
    # Get all users except current user
    all_users = User.objects.exclude(id=request.user.id).order_by("username")

    # Get unread count for navbar
    total_unread = MessageEntry.get_unread_count(request.user)

    context = {
        "users": all_users,
        "total_unread": total_unread,
    }

    return render(request, "core/new_message.html", context)


@login_required
@ensure_csrf_cookie
def recipe_list(request):
    """Display all recipes, prioritizing those with matching ingredients"""
    # Get all recipes
    recipes = Recipe.objects.all()

    # Get user's food entries (ingredients they have)
    user_ingredients = FoodEntry.objects.filter(user=request.user)
    user_ingredient_names = [ing.name.lower() for ing in user_ingredients]

    # Process recipes and calculate match score
    recipes_data = []
    for recipe in recipes:
        # Count how many ingredients from the recipe the user has
        matching_ingredients = []
        for ingredient in recipe.ingredients:
            if ingredient.lower() in user_ingredient_names:
                matching_ingredients.append(ingredient)

        match_count = len(matching_ingredients)
        total_ingredients = len(recipe.ingredients)
        match_percentage = (
            (match_count / total_ingredients * 100) if total_ingredients > 0 else 0
        )

        recipes_data.append(
            {
                "recipe": recipe,
                "match_count": match_count,
                "total_ingredients": total_ingredients,
                "match_percentage": match_percentage,
                "matching_ingredients": matching_ingredients,
            }
        )

    # Sort recipes: first by match_count (descending), then by name
    recipes_data.sort(key=lambda x: (-x["match_count"], x["recipe"].name))

    # Calculate stats
    total_recipes = len(recipes_data)
    recipes_with_matches = len([r for r in recipes_data if r["match_count"] > 0])

    # Check if user is admin
    is_admin = hasattr(request.user, "profile") and request.user.profile.is_custom_admin

    context = {
        "recipes_data": recipes_data,
        "total_recipes": total_recipes,
        "recipes_with_matches": recipes_with_matches,
        "is_admin": is_admin,
    }

    return render(request, "core/recipe_list.html", context)


@login_required
def recipe_detail(request, recipe_id):
    """Return recipe details as JSON for the modal"""
    recipe = get_object_or_404(Recipe, id=recipe_id)

    # Get user's food entries to check matching ingredients
    user_ingredients = FoodEntry.objects.filter(user=request.user)
    user_ingredient_names = [ing.name.lower() for ing in user_ingredients]

    # Find matching ingredients
    matching_ingredients = []
    for ingredient in recipe.ingredients:
        if ingredient.lower() in user_ingredient_names:
            matching_ingredients.append(ingredient)

    return JsonResponse(
        {
            "id": recipe.id,
            "name": recipe.name,
            "ingredients": recipe.ingredients,
            "quantity": recipe.quantity,
            "instructions": recipe.instructions,
            "image_url": recipe.image_url,
            "matching_ingredients": matching_ingredients,
        }
    )


@login_required
@ensure_csrf_cookie
def recipe_import(request):
    """Admin-only page to bulk import recipes from JSON"""
    # Check if user is admin
    if not hasattr(request.user, "profile") or not request.user.profile.is_custom_admin:
        return redirect("core:recipe_list")

    if request.method == "POST":
        try:
            data = json.loads(request.body)
            json_string = data.get("json_data", "")

            if not json_string:
                return JsonResponse(
                    {"success": False, "error": "No JSON data provided"}, status=400
                )

            # Parse the JSON string
            recipe_data = json.loads(json_string)

            if "recipes" not in recipe_data:
                return JsonResponse(
                    {
                        "success": False,
                        "error": 'Invalid JSON format. Expected a "recipes" array.',
                    },
                    status=400,
                )

            recipes_list = recipe_data["recipes"]
            created_count = 0
            errors = []

            for idx, recipe_item in enumerate(recipes_list):
                try:
                    # Extract recipe fields
                    name = recipe_item.get("name")
                    ingredients_data = recipe_item.get("ingredients", [])
                    instructions = recipe_item.get("instructions", "")
                    image_url = recipe_item.get("image_url", "")

                    if not name:
                        errors.append(f"Recipe {idx + 1}: Missing name")
                        continue

                    # Parse ingredients into separate arrays
                    ingredients = []
                    quantities = []

                    for ing in ingredients_data:
                        if isinstance(ing, dict):
                            ingredients.append(ing.get("name", ""))
                            quantities.append(ing.get("quantity", ""))
                        else:
                            # Handle case where ingredient is just a string
                            ingredients.append(str(ing))
                            quantities.append("")

                    # Create recipe
                    Recipe.objects.create(
                        name=name,
                        ingredients=ingredients,
                        quantity=quantities,
                        instructions=instructions,
                        image_url=image_url or "",
                    )
                    created_count += 1

                except Exception as e:
                    errors.append(
                        f"Recipe {idx + 1} ({recipe_item.get('name', 'Unknown')}): {str(e)}"
                    )

            return JsonResponse(
                {
                    "success": True,
                    "created_count": created_count,
                    "errors": errors,
                    "message": f"Successfully created {created_count} recipe(s)",
                }
            )

        except json.JSONDecodeError as e:
            return JsonResponse(
                {"success": False, "error": f"Invalid JSON: {str(e)}"}, status=400
            )
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=400)

    # GET request - show the import form
    return render(request, "core/recipe_import.html")


@login_required
@require_http_methods(["DELETE"])
def delete_recipe(request, recipe_id):
    """Delete a recipe (admin only)"""
    # Check if user is admin
    if not hasattr(request.user, "profile") or not request.user.profile.is_custom_admin:
        return JsonResponse(
            {"success": False, "error": "Only administrators can delete recipes"},
            status=403,
        )

    try:
        recipe = get_object_or_404(Recipe, id=recipe_id)
        recipe.delete()
        return JsonResponse({"success": True, "message": "Recipe deleted successfully"})
    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)}, status=400)
