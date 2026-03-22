"""
Configuration des URLs du projet reservation_system.
Routes : administration, spectacles, comptes utilisateurs.
"""
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from reservations import views

urlpatterns = [
    # Administration Django
    path('admin/', admin.site.urls),

    # Gestion des spectacles
    path('shows/', views.show_list, name='show_list'),
    path('shows/create/', views.create_show, name='create_show'),
    path('shows/edit/<int:show_id>/', views.edit_show, name='edit_show'),
    path('shows/delete/<int:show_id>/', views.delete_show, name='delete_show'),

    # Comptes utilisateurs
    path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    path('accounts/register/', views.register, name='register'),
    path('accounts/profile/', views.profile, name='profile'),
]