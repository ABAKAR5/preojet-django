"""
Configuration de l'interface d'administration Django.
Enregistre les modeles Show et Reservation.
"""
from django.contrib import admin

from .models import Reservation, Show


@admin.register(Show)
class ShowAdmin(admin.ModelAdmin):
    """Configuration de l'affichage des spectacles dans l'admin."""

    list_display  = ('title', 'date', 'location', 'price')
    search_fields = ('title', 'location')
    ordering      = ('date',)


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    """Configuration de l'affichage des reservations dans l'admin."""

    list_display  = ('user', 'show', 'seats', 'reserved_at')
    list_filter   = ('show',)
    ordering      = ('-reserved_at',)