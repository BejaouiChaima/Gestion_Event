import json
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from events.models import Event
from notifications.models import Notification
from participer.models import Participation


@login_required(login_url='/user/login/')
def user_dashboard(request):
    events = Event.objects.all()
    return render(request, 'dashboard/user_dashboard.html', {'events': events})


@login_required(login_url='/user/login/')
def admin_dashboard(request):

    total_users = User.objects.count()
    total_events = Event.objects.count()
    total_participations = Participation.objects.count()
    

    events = Event.objects.all()
    event_names = [e.title for e in events]
    participations_counts = [Participation.objects.filter(event=e).count() for e in events]
    total_cancellations = Participation.objects.filter(status='annulée').count()
    context = {
        'total_users': total_users,
        'total_events': total_events,
        'total_participations': total_participations,
        'total_cancellations': total_cancellations,
        'events': events,
        'event_names_json': json.dumps(event_names),
        'participations_json': json.dumps(participations_counts),
    }

    return render(request, 'dashboard/admin_dashboard.html', context)
def admin_notifications(request):
    notifications = Notification.objects.all().order_by('-created_at')
    return render(request, 'notifications/notifications_list.html', {'notifications': notifications})
