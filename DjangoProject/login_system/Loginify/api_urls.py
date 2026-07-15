from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_all_users, name='api_get_all_users'),
    path('get/', views.get_user_by_email, name='api_get_user_by_email'),
    path('update/', views.update_user, name='api_update_user'),
    path('delete/', views.delete_user, name='api_delete_user'),
]
