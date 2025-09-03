from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

from decimal import Decimal
# Create your models here.
from cart1.models import Cart1
from product.models import Product

class Cart_Product1(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='cart_products')
    cart = models.ForeignKey( Cart1,on_delete=models.CASCADE, related_name='cart_products')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    quantity = models.IntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(2000)
        ]
    )

    def __str__(self):
        return f"{self.product.name} (Cart ID: {self.cart.id})"
		
		
		