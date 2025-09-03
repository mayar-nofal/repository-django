from django.db import models
from user.models import UserProfile
from django.utils import timezone
from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import datetime, date
# Create your models here.
class Product(models.Model):
    ROLE_CHOICES = [
        ('damascus', 'Damascus'),
        ('homs', 'Homs'),
        ('aleppo', 'Aleppo'),
    ]


    ROLE_CHOICES1 = [
        ('lebanon', 'Lebanon'),
        ('syria', 'Syria'),
        ('jordan', 'Jurdan'),
        ('iraq', 'Iraq'),
        ('saudi arabic','Saudi arabic'),


    ]

    
    ROLE_CHOICES2 = [
        ('small', 'Small'),
        ('medium', 'Medium'),
        ('big', 'Big'),
       


    ]

    user_id = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='products')
    weight = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    origin=models.CharField(max_length=30, choices=ROLE_CHOICES1, default='syria')
    name = models.CharField(max_length=255)
    size=models.CharField(max_length=10, choices=ROLE_CHOICES2, default='small')
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    quantity= models.IntegerField(
    validators=[
        MinValueValidator(0),
        MaxValueValidator(2000)
    ],default=0)
    price_now = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))

    description= models.TextField()
   # quantity= models.IntegerField(max_length=2000,min_length=0)
    price_previous= models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    price_updated1 = models.BooleanField(default=False)
    price_updated2 = models.BooleanField(default=False)
    price_updated3= models.BooleanField(default=False)
    price_updated4= models.BooleanField(default=False)
    price_updated0= models.BooleanField(default=False)
    date = models.DateField()
    type = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    views = models.IntegerField(default=0)
    city=models.CharField(max_length=10, choices=ROLE_CHOICES, default='damascus')
    
    
    def __str__(self):
        return f"{self.name} (by {self.user_id.email})"
    
    def update_price_if_expired(self):
     
     date_string=str(self.date)
     date_object = datetime.strptime(date_string, '%Y-%m-%d').date()
     difference_days = (date_object-timezone.now().date() ).days

     if difference_days < 51 and self.price_updated0==False:
        self.price_previous = self.price_now
        self.price_updated0 = True
        self.save()
    

     if 30 <= difference_days <= 50 and self.price_updated1==False:
        self.price_now = Decimal(str(self.price_previous)) * Decimal('0.80')
        self.price_updated1 = True
        self.save()
        
       

     if 15 <= difference_days < 30 and self.price_updated2==False:
        self.price_now = Decimal(str(self.price_previous)) * Decimal('0.60')
        self.price_updated2 = True
        self.save()
        

     if 9 <= difference_days < 15 and self.price_updated3==False:
        self.price_now = Decimal(str(self.price_previous)) * Decimal('0.50')
        self.price_updated3 = True
        self.save()
        
        

     if 1 <= difference_days < 5 and self.price_updated4==False:
        self.price_now = Decimal(str(self.price_previous)) * Decimal('0.15')
        self.price_updated4 = True
        self.save()
        
      
     
     