from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('liste/', views.events_home, name='events_home'),
    path('participate/<int:event_id>/', views.participate_event, name='participate_event'),
    path('events/', views.event_list, name='event_list'),
    path('events/add/', views.add_event, name='add_event'),
    path('events/edit/<int:event_id>/', views.edit_event, name='edit_event'),
    path('events/delete/<int:event_id>/', views.delete_event, name='delete_event'),
]
