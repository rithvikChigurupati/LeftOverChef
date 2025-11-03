from django.urls import path
from . import views

app_name = "admin_panel"

urlpatterns = [
    path("", views.dashboard_view, name="dashboard"),
    path("food-entries/", views.food_entries_view, name="food_entries"),
    path("food-entries/edit/<int:entry_id>/", views.edit_food_entry, name="edit_food_entry"),
    path("food-entries/delete/<int:entry_id>/", views.delete_food_entry, name="delete_food_entry"),
]
