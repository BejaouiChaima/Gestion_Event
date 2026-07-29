from django.contrib import admin
from .models import Event 
from django.urls import reverse
from django.utils.html import format_html

class EventAdmin(admin.ModelAdmin):
    list_display = ['nom', 'date', 'view_button', 'delete_button']
    actions = ['delete_selected']
    def view_button(self, obj):
        return format_html('<a href="{}">👁️ Voir</a>', 
                          reverse('admin:events_event_change', args=[obj.id]))
    view_button.short_description = ''
    
    def delete_button(self, obj):
        return format_html('<a href="{}" style="color: red;">🗑️ Supprimer</a>', 
                          reverse('admin:events_event_delete', args=[obj.id]))
    delete_button.short_description = 'actions'


admin.site.register(Event)