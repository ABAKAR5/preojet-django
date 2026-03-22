"""
Module contenant les modeles de donnees du systeme de reservation.
Modeles : Show (spectacle), Reservation (reservation d'un spectacle).
"""
from django.db import models
from django.contrib.auth.models import User


class Show(models.Model):
    """Modele representant un spectacle (cinema, theatre ou concert)."""

    title       = models.CharField(max_length=200)
    description = models.TextField()
    date        = models.DateTimeField()
    location    = models.CharField(max_length=200)
    price       = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        """Metadonnees du modele Show."""
        ordering = ['date']

    def __str__(self):
        """Retourne le titre du spectacle."""
        return str(self.title)


class Reservation(models.Model):
    """Modele representant la reservation d'un spectacle par un utilisateur."""

    user        = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='reservations'
    )
    show        = models.ForeignKey(
        Show, on_delete=models.CASCADE, related_name='reservations'
    )
    seats       = models.IntegerField()
    reserved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        """Metadonnees du modele Reservation."""
        ordering = ['-reserved_at']

    def __str__(self):
        """Retourne une representation lisible de la reservation."""
        return f"{self.user} - {self.show}"""