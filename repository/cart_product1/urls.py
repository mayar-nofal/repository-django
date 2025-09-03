from django.urls import path
from . import views
urlpatterns = [
    path('addtocart/<int:pk>/', views.add_to_cart, name='addtocart'),
    path('item_cart_edit/<int:pk>/', views.item_cart_edit, name='item_cart_edit'),
    path('item_cart_delete/<int:pk>/', views.item_cart_delete, name='item_cart_delete'),
    path('showmycart/', views.showmycart, name='showmycart'),
   

]



