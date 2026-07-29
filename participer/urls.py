from django.urls import path
from . import views

urlpatterns = [
    path('confirmer/<int:event_id>/', views.confirmer_participation, name='confirmer_participation'),
     path('mes/', views.mes_participations, name='mes_participations'),
     path('participations/', views.participation_list, name='participation_list'),
    path('participation/cancel/<int:participation_id>/', views.cancel_participation, name='cancel_participation'),
]
