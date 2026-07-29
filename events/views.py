from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from events.models import Event
from notifications.utils import notify_user

def home(request):
    return render(request, 'events/home.html')

@login_required(login_url='/user/login/')
def events_home(request):
    return render(request, 'events/events_home.html')
@login_required
def participate_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    # Logique d’enregistrement de la participation (à faire plus tard)
    messages.success(request, f"Tu participes à l'événement : {event.title} 🎉")
    return redirect('user_dashboard')
def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/events_list.html', {'events': events})
def add_event(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        date = request.POST.get('date')
        location = request.POST.get('location')
        capacity = request.POST.get('capacity')  # récupération du nombre de places
        created_by = request.user

        event = Event.objects.create(
            title=title,
            description=description,
            date=date,
            location=location,
            capacity=capacity if capacity else None,  # None si vide
            created_by=created_by
        )
        messages.success(request, "Événement créé avec succès.")
        for u in User.objects.filter(is_superuser=False):
            notify_user(u, f"Un nouvel événement a été ajouté : {event.title}")
        return redirect('event_list')
      
    return render(request, 'events/add_event.html')


def edit_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        event.title = request.POST.get('title')
        event.description = request.POST.get('description')
        event.date = request.POST.get('date')
        event.location = request.POST.get('location')
        capacity = request.POST.get('capacity')
        event.capacity = capacity if capacity else None
        event.save()
        messages.success(request, "Événement mis à jour avec succès.")
        return redirect('event_list')

    return render(request, 'events/edit_event.html', {'event': event})

def delete_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    event.delete()
    messages.success(request, "Événement supprimé avec succès.")
    return redirect('event_list')