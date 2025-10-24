from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import FoodEntry
from .utils import upload_image_to_s3, delete_image_from_s3
import json

# Create your views here.

def dashboard(request):
    return render(request, 'dashboard.html')

@login_required
def pantry(request):
    # Get search query
    search_query = request.GET.get('search', '')
    
    # Get food entries for the current user only
    ingredients = FoodEntry.objects.filter(user=request.user)
    
    # Filter by search query if provided
    if search_query:
        ingredients = ingredients.filter(name__icontains=search_query)
    
    # Calculate days until expiration for each ingredient
    now = timezone.now()
    ingredients_data = []
    for ingredient in ingredients:
        days_left = (ingredient.expire_date - now).days
        ingredients_data.append({
            'id': ingredient.id,
            'name': ingredient.name,
            'size': ingredient.size,
            'tags': ingredient.tags,
            'category': ingredient.tags[0] if ingredient.tags else 'Other',
            'expire_date': ingredient.expire_date,
            'days_left': days_left,
            'image_url': ingredient.image_url,
        })
    
    # Get expiring ingredients (3 days or less)
    expiring_ingredients = [ing for ing in ingredients_data if ing['days_left'] <= 3]
    
    # Get unique categories
    categories = set()
    for ing in ingredients_data:
        if ing['tags']:
            categories.update(ing['tags'])
    
    # Calculate stats
    total_items = len(ingredients_data)
    expiring_count = len(expiring_ingredients)
    categories_count = len(categories)
    
    context = {
        'ingredients': ingredients_data,
        'expiring_ingredients': expiring_ingredients,
        'total_items': total_items,
        'expiring_count': expiring_count,
        'categories_count': categories_count,
        'search_query': search_query,
    }
    
    return render(request, 'pantry.html', context)

@login_required
@require_http_methods(["POST"])
def add_ingredient(request):
    # try:
        image_url = None
        
        # Check if request contains files (multipart form data)
        if request.FILES:
            # Handle multipart form data with image upload
            name = request.POST.get('name')
            size = request.POST.get('size')
            tags = request.POST.getlist('tags') or [request.POST.get('category', 'Other')]
            expire_date_str = request.POST.get('expire_date')
            image_file = request.FILES.get('image')
            
            if not all([name, size, expire_date_str]):
                return JsonResponse({
                    'success': False,
                    'error': 'Missing required fields'
                }, status=400)
            
            # Upload image to S3 if provided
            if image_file:
                image_url = upload_image_to_s3(image_file)
                if not image_url:
                    return JsonResponse({
                        'success': False,
                        'error': 'Failed to upload image'
                    }, status=400)
            
            # Parse the expiration date
            from datetime import datetime
            expire_date = datetime.strptime(expire_date_str, '%Y-%m-%d')
            expire_date = timezone.make_aware(expire_date)
            
            # Create new ingredient
            ingredient = FoodEntry.objects.create(
                user=request.user,
                name=name,
                size=size,
                tags=tags,
                expire_date=expire_date,
                image_url=image_url
            )
            
        else:
            # Handle JSON data (existing functionality)
            data = json.loads(request.body)
            
            # Parse the expiration date
            from datetime import datetime
            expire_date = datetime.strptime(data['expire_date'], '%Y-%m-%d')
            expire_date = timezone.make_aware(expire_date)
            
            # Create new ingredient
            ingredient = FoodEntry.objects.create(
                user=request.user,
                name=data['name'],
                size=data['size'],
                tags=data.get('tags', []),
                expire_date=expire_date,
                image_url=data.get('image_url')
            )
        
        return JsonResponse({
            'success': True,
            'id': ingredient.id,
            'message': 'Ingredient added successfully'
        })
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
        return JsonResponse({
            'success': True,
            'message': 'Ingredient deleted successfully'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=400)