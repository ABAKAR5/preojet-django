"""Tests unitaires pour l'application de gestion des reservations."""
from django.test import TestCase
from django.contrib.auth.models import User

from .models import Reservation, Show


class ShowModelTest(TestCase):
    """Tests unitaires pour le modele Show."""

    def setUp(self):
        """Cree un spectacle de test avant chaque test."""
        self.show = Show.objects.create(
            title='Concert Test',
            description='Un concert de test',
            location='Salle A',
            price=15.00,
        )

    def test_show_str_returns_string(self):
        """Verifie que __str__ retourne bien une chaine de caracteres."""
        self.assertIsInstance(str(self.show), str)

    def test_show_creation(self):
        """Verifie qu'un spectacle est correctement cree en base."""
        self.assertEqual(self.show.title, 'Concert Test')
        self.assertEqual(Show.objects.count(), 1)

    def test_show_price_positive(self):
        """Verifie que le prix est positif."""
        self.assertGreater(self.show.price, 0)


class ReservationModelTest(TestCase):
    """Tests unitaires pour le modele Reservation."""

    def setUp(self):
        """Cree un utilisateur, un spectacle et une reservation de test."""
        self.user = User.objects.create_user(
            username='testuser', password='testpass123'
        )
        self.show = Show.objects.create(
            title='Theatre Test',
            description='Un theatre de test',
            location='Salle B',
            price=20.00,
        )
        self.reservation = Reservation.objects.create(
            user=self.user, show=self.show, seats=2
        )

    def test_reservation_str(self):
        """Verifie que __str__ retourne une chaine lisible."""
        self.assertIsInstance(str(self.reservation), str)

    def test_reservation_creation(self):
        """Verifie qu'une reservation est correctement creee."""
        self.assertEqual(self.reservation.seats, 2)
        self.assertEqual(Reservation.objects.count(), 1)