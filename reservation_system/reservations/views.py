"""
Vues de l'application de gestion des reservations de spectacles.
Contient les vues pour : spectacles, inscription, profil, paiement Stripe.
"""
# 1. Imports Django
import stripe
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

# 2. Imports locaux
from .models import Show

stripe.api_key = settings.STRIPE_SECRET_KEY

# URL de base pour les redirections Stripe
your_domain = "http://127.0.0.1:8000"


@login_required
def show_list(request):
    """Affiche la liste de tous les spectacles disponibles."""
    shows = Show.objects.all()
    return render(
        request, 'reservations/show_list.html', {'shows': shows}
    )


@login_required
def create_show(request):
    """Permet a un organisateur de creer un nouveau spectacle."""
    if request.method == 'POST':
        Show.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            date=request.POST.get('date'),
            location=request.POST.get('location'),
            price=request.POST.get('price'),
        )
        return redirect('show_list')
    return render(request, 'reservations/create_show.html')


@login_required
def edit_show(request, show_id):
    """Permet de modifier les informations d'un spectacle existant."""
    show = get_object_or_404(Show, id=show_id)
    if request.method == 'POST':
        show.title       = request.POST.get('title')
        show.description = request.POST.get('description')
        show.date        = request.POST.get('date')
        show.location    = request.POST.get('location')
        show.price       = request.POST.get('price')
        show.save()
        return redirect('show_list')
    return render(
        request, 'reservations/edit_show.html', {'show': show}
    )


@login_required
def delete_show(request, show_id):
    """Supprime un spectacle apres confirmation."""
    show = get_object_or_404(Show, id=show_id)
    show.delete()
    return redirect('show_list')


def register(request):
    """Gere l'inscription d'un nouvel utilisateur."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(
        request, 'registration/register.html', {'form': form}
    )


@login_required
def profile(request):
    """Affiche le profil de l'utilisateur connecte."""
    return render(request, 'registration/profile.html')


def create_checkout_session(request):
    """Cree une session de paiement Stripe pour un billet."""
    checkout_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': 'Show Ticket'},
                'unit_amount': 2000,
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url=your_domain + '/success/',
        cancel_url=your_domain + '/cancel/',
    )
    return JsonResponse({'id': checkout_session.id})