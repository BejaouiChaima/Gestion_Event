from django.urls import path
 
from dashboard import views
from events.views import participate_event  

urlpatterns = [
    path('user/', views.user_dashboard, name='user_dashboard'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('participate/<int:event_id>/', participate_event, name='participate_event'),
    path('notifications/', views.admin_notifications, name='admin_notifications'),
]
