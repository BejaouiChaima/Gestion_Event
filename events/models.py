from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    capacity = models.PositiveIntegerField(null=True, blank=True)
    def __str__(self):
        return self.title
    
    def available_places(self):
       
        total_participants = self.participation_set.filter(status="participe").count()
        if self.capacity is not None:
            return self.capacity - total_participants
        return None 