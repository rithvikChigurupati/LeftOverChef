from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.dashboard, name='dashboard'), # {base_url}/dashboard/
    path('pantry/', views.pantry, name='pantry'), # {base_url}/dashboard/pantry
    path('pantry/add/', views.add_ingredient, name='add_ingredient'),
    path('pantry/delete/<int:ingredient_id>/', views.delete_ingredient, name='delete_ingredient'),
    # Messaging URLs - specific patterns must come BEFORE the catch-all <str:conversation_id> pattern
    path('messages/', views.messages_inbox, name='messages_inbox'),
    path('messages/new/', views.new_message, name='new_message'),
    path('messages/send/', views.send_message, name='send_message'),
    path('messages/create/', views.create_conversation, name='create_conversation'),
    path('messages/create-group/', views.create_group_conversation, name='create_group_conversation'),
    path('messages/<str:conversation_id>/', views.conversation_view, name='conversation'),
]
