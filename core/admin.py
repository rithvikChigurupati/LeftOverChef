from django.contrib import admin
from .models import FoodEntry

# Register your models here.

@admin.register(FoodEntry)
class FoodEntryAdmin(admin.ModelAdmin):
    list_display = ('name', 'size', 'expire_date', 'created_at')
    list_filter = ('expire_date', 'created_at')
    search_fields = ('name', 'tags')
    ordering = ('-expire_date',)
