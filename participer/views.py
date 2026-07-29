
from pyexpat.errors import messages
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from events.models import Event
from .models import Participation
from notifications.utils import notify_admin, notify_user
from .models import User
@login_required
def confirmer_participation(request, event_id):
    if request.method == 'POST':
        event = Event.objects.get(id=event_id)
        user = request.user

     
        deja_participe = Participation.objects.filter(event=event, user=user, status="participe").exists()
        if deja_participe:
            return JsonResponse({'success': False, 'message': "Tu as déjà participé à cet événement."})

     
        if event.capacity is not None and event.available_places() <= 0:
            return JsonResponse({'success': False, 'message': "Désolé, l'événement est complet."})

      
        Participation.objects.create(event=event, user=user)
        notify_admin(f"{user.username} a participé à {event.title}")
        return JsonResponse({'success': True, 'message': "Participation confirmée !"})

    return JsonResponse({'success': False, 'message': "Méthode non autorisée."})

@login_required
def mes_participations(request):
    participations = Participation.objects.filter(user=request.user).select_related('event')
    return render(request, 'participer/mes_participations.html', {'participations': participations })


def participation_list(request):
    participations = Participation.objects.select_related('user', 'event').all()
    return render(request, 'participer/participations_list.html', {'participations': participations})

@login_required
def cancel_participation(request, participation_id):
    participation = get_object_or_404(Participation, id=participation_id)
    participation.status = "annulée"
    participation.save()

   
    notify_user(
        participation.user,
        f"Votre participation à l'événement '{participation.event.title}' a été annulée."
    )


    event = participation.event
    remaining = event.available_places() 
    if remaining > 0:
        users = User.objects.filter(is_superuser=False).exclude(id=participation.user.id)
        for user in users:
            notify_user(
                user,
                f"Une place est maintenant disponible pour l'événement '{event.title}' !"
            )

    return redirect('participation_list')
