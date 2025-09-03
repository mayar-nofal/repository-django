from django.db import models
from django.utils import timezone
from datetime import timedelta

class UserProfile(models.Model):
    ROLE_CHOICES = [
    
        ('seller', 'Seller'),
        ('customer', 'Customer'),
    ]

    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    username =  models.EmailField(unique=True,default="user@gmail.com")
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)  # Use hashed passwords in real apps
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='viewer')

    

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.role})"