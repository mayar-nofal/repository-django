from django.shortcuts import render
from .models import Cart_Product1
from cart1.models import Cart1
from user.models import UserProfile
from product.models import Product
from django.shortcuts import render, redirect, get_object_or_404
# Create your views here.

def add_to_cart(request,pk):
 product = get_object_or_404(Product, pk=pk)
 if request.method == 'POST':


   user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
   cart_user=Cart1.objects.filter(user=user).first()
   count_cart=Cart1.objects.filter(user=user).count()

   if count_cart==0:
      cart_user=Cart1.objects.create(user=user)

      

   quantity_str = request.POST.get('quantity', '1').strip()
   quantity = int(quantity_str)
   count= Cart_Product1.objects.filter(product=product,cart=cart_user).count()
   if quantity<=product.quantity and count==0:
    
      product.quantity=product.quantity-quantity
      product.save()
      total_price=product.price_now*quantity
      Cart_Product1.objects.create(product=product,cart=cart_user,quantity=quantity,total_price=total_price)
      count=Cart_Product1.objects.filter(product=product,cart=cart_user).count()
      return redirect('showmycart')
   elif quantity<=product.quantity and count!=0:
      
       product.quantity=product.quantity-quantity
       product.save()
       total_price=product.price_now*quantity
     
    
       cart= Cart_Product1.objects.filter(product=product,cart=cart_user).first()
       cart.total_price=cart.total_price+total_price
       cart.quantity=cart.quantity+quantity
       cart.save()

      
       return redirect('showmycart')
 return redirect('writecommenttuser',pk=product.id)
   

"""
def showmycart(request):
  user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
  cart= Cart1.objects.filter(user=user)
  cart_product=Cart_Product1.objects.filter(cart=cart)

  return render(request, 'mycart.html', {'cart_product': cart_product,'total_price': 2})

"""

def showmycart(request):
   # Get the user profile
    user_id = request.session.get('user_id')
    if not user_id:
        # Handle case where user is not logged in or session ID is missing
        # Maybe redirect to login or show an empty cart
        return render(request, 'mycart.html', {'cart_product': [], 'total_price': 0})

    user = get_object_or_404(UserProfile, id=user_id)

    # Get the user's cart (assuming one cart per user, or getting the active one)
    # Using .first() to get a single cart object, or handling the case where it might not exist
    cart = Cart1.objects.filter(user=user).first()
 
    cart_product = []
    total_price = 0

    if cart: # Only proceed if a cart exists for the user
        # Get all cart items related to this specific cart
        cart_product = Cart_Product1.objects.filter(cart=cart).select_related('product')
        # .select_related('product') is an optimization to fetch related product data
        # in the same query, preventing N+1 queries.

        # Calculate the total price by iterating through each item in the cart
    cart_user= Cart_Product1.objects.filter(cart=cart)
    total=0
    for object in cart_user:
       total=total+object.total_price

    return render(request, 'mycart.html', {'cart_product': cart_product,'total': total})





def item_cart_delete(request, pk):
    cart = get_object_or_404(Cart_Product1, pk=pk)
    cart.delete()
 
    return redirect('showmycart')
 
 

def item_cart_edit(request, pk):
   cart = get_object_or_404(Cart_Product1, pk=pk)
   if request.method == 'POST':
      quantity_str = request.POST.get('quantity', '1').strip()
      quantity = int(quantity_str)
      cart.quantity=quantity
      cart.total_price=cart.product.price_now* quantity
      cart.save()
      return redirect('showmycart')
 

  