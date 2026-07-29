from notifications.models import Notification


def notification_count(request):
    if request.user.is_authenticated:
        count = Notification.objects.filter(user=request.user, is_read=False).count()
    else:
        count = 0
    return {'notification_count': count}

def notifications_data(request):
    if request.user.is_authenticated:
      
        unread_count = Notification.objects.filter(user=request.user, is_read=False).count()
        
       
        notifications = Notification.objects.filter(user=request.user).order_by('-created_at')[:5]
    else:
        notifications = []
        unread_count = 0
    
    return {
        'notifications': notifications,
        'notification_count': unread_count
    }