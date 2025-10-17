from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.dashboard, name='dashboard'), # {base_url}/dashboard/
    path('pantry/', views.pantry, name='pantry'), # {base_url}/dashboard/pantry
    path('pantry/add/', views.add_ingredient, name='add_ingredient'),
    path('pantry/delete/<int:ingredient_id>/', views.delete_ingredient, name='delete_ingredient'),
]
