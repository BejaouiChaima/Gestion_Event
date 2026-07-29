from .models import Notification
from django.contrib.auth.models import User

def notify_admin(message):

    admins = User.objects.filter(is_superuser=True)
    for admin in admins:
        Notification.objects.create(user=admin, message=message)

def notify_user(user, message):
    """Créer une notification pour un utilisateur spécifique"""
    Notification.objects.create(user=user, message=message)        
