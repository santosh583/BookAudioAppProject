from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    interests = models.TextField(blank=True, help_text="Comma-separated list of interests")

    def __str__(self):
        return self.user.username
