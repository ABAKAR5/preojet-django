"""Configuration de l'application Django 'reservations'."""
from django.apps import AppConfig


class ReservationsConfig(AppConfig):
    """Classe de configuration de l'application reservations."""

    default_auto_field = 'django.db.models.BigAutoField'
    name               = 'reservations'
    verbose_name       = 'Gestion des Reservations'