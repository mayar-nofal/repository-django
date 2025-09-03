from django.db import models

# Create your models here.

		
from user.models import UserProfile	
		
		
class Cart1(models.Model):
   
    user= models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='cart')
    
    def __str__(self):
        return f"Cart by {self.user.email if self.user else 'Anonymous'} on {self.pk}"
    
