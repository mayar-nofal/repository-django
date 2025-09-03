from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
# Create your models here.
from django.db import models
from user.models import UserProfile
from product.models import Product

# Create your models here.
class Message(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='message')

    contentt = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.email if self.user else 'Anonymous'} on {self.contentt}"