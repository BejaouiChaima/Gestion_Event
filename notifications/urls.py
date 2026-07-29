from django.urls import path
from .views import notifications_list
from . import views

urlpatterns = [
    path('', notifications_list, name='notifications_list'),
    path('mark-read/', views.mark_notification_read, name='mark_notification_read'),
    path('mark-all-read/', views.mark_all_notifications_read, name='mark_all_notifications_read'),
]
