from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import FoodEntry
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
    try:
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
            expire_date=expire_date
        )
        
        return JsonResponse({
            'success': True,
            'id': ingredient.id,
            'message': 'Ingredient added successfully'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=400)

@login_required
@require_http_methods(["DELETE"])
def delete_ingredient(request, ingredient_id):
    try:
        ingredient = get_object_or_404(FoodEntry, id=ingredient_id, user=request.user)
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