from django.contrib import admin
from .models import FoodEntry

# Register your models here.

@admin.register(FoodEntry)
class FoodEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'size', 'expire_date', 'created_at')
    list_filter = ('user', 'expire_date', 'created_at')
    search_fields = ('name', 'tags', 'user__username')
    ordering = ('-expire_date',)
    list_select_related = ('user',)
