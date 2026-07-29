from django.shortcuts import render
from .models import Notification
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

@login_required
def notifications_list(request):
  
    notifications_list = Notification.objects.filter(user=request.user).order_by('-created_at')
    

    paginator = Paginator(notifications_list, 4)
    page_number = request.GET.get('page')
    notifications = paginator.get_page(page_number)
    
    return render(request, 'notifications/notifications_list.html', {
        'notifications': notifications
    })
@login_required
@csrf_exempt
def mark_notification_read(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        notif_id = data.get('id')
        notif = Notification.objects.filter(id=notif_id, user=request.user).first()
        if notif:
            notif.is_read = True
            notif.save()
            return JsonResponse({'success': True})
    return JsonResponse({'success': False})



@login_required
@csrf_exempt
def mark_all_notifications_read(request):
    if request.method == 'POST':
        try:
            # Marquer toutes les notifications de l'utilisateur comme lues
            notifications = Notification.objects.filter(user=request.user, is_read=False)
            updated_count = notifications.update(is_read=True)
            
            return JsonResponse({
                'success': True,
                'message': f'{updated_count} notifications marquées comme lues'
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    return JsonResponse({'success': False, 'error': 'Méthode non autorisée'})