from django.urls import path
from . import views

urlpatterns = [
    path("admin/users/", views.admin_user_list, name="admin:user_list"),
    path("admin/users/<int:user_id>/update_role/", views.update_user_role, name="admin:update_user_role"),
]
