from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path('', RedirectView.as_view(url='login/', permanent=False), name='account_root_redirect'),
    path('signup/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('confirmation/', views.confirmation_view, name='confirmation'),
    path('success/', views.success_view, name='success'),
    path('hello/', views.hello_world, name='hello_world'),
]
