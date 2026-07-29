from django.db import models
from django.contrib.auth.models import User
from events.models import Event  

class Participation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    date_participation = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, default="participe")
    def __str__(self):
        return f"{self.user.username} participe à {self.event.title}"
