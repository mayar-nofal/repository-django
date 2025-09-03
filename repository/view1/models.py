from django.db import models

# Create your models here.
from django.db import models
from user.models import UserProfile
from product.models import Product

# Create your models here.
class View(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    


    def __str__(self):
        return f"View by {self.user.email if self.user else 'Anonymous'} on {self.product.name}"