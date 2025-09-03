from django.utils import timezone
from product.models import Product
from message.models import Message
from user.models import UserProfile
#from view.models import View
from comment.models import Comment
from view1.models import View
from datetime import datetime, date
# Create your views here.
from django.contrib import messages

import re
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
def home(request):
      results = Product.objects.all()
      messages.success(request, 'All product')
      return render(request, 'index.html',{'results':results})

def logout_va(request):
    # Manually remove session data
    if 'user_id' in request.session:
        del request.session['user_id']

    # Optionally clear all session data
    # request.session.flush()

    return render(request, 'login.html')  # Redire




def add_product(request):
     
    
    
      

    if request.method == 'POST':
        name = request.POST.get('name')
        item_type = request.POST.get('type')
        phone= request.POST.get('phone_number')
        price = request.POST.get('price')
        date = request.POST.get('date')
        city = request.POST.get('city')
        image = request.FILES.get('image')
        weight = request.POST.get('weight')
        size = request.POST.get('size')
        origin = request.POST.get('origin')
        quantity = request.POST.get('quantity')
        description = request.POST.get('description')
        user = get_object_or_404(UserProfile, id=request.session.get('user_id'))

        if not all([name,item_type, phone, price, image,size,city,quantity,origin,description,weight]):
              
              return render(request, 'addproduct.html')

        phone_pattern = r'^\+963\d{9}$'
        price = float(price)

        date_string=str(date)
        date_object = datetime.strptime(date_string, '%Y-%m-%d').date()
        difference_days = (date_object-timezone.now().date() ).days 

        if not re.match(phone_pattern, phone) or  price<=0 or  difference_days<=0 or float(weight)<=0 or int(quantity)<=0:
          
            return render(request, 'addproduct.html')
        
      
        

    
        product= Product.objects.create(
        name=name,
        image=image,
        type=item_type,
        price_now=price,
        price_previous=0,
        date=date,
        phone_number=phone,
        views=0,
        user_id=user,
        city=city,
        quantity=quantity,
        description=description,
        origin=origin,
        size=size,
        weight=weight


           )
        product.update_price_if_expired()
        
        if product:
            
               return redirect('writecommentt',pk=product.id)

      
    return render(request, 'addproduct.html')

        # Update item fields
       
      
       
     




                    
       
     
       
            

 




def register(request):
    

     return render(request, 'register.html')



def login(request):
  
     return render(request, 'login.html')


def index(request):
       results = Product.objects.all()
       message=Message.objects.all()
       messages.success(request, 'All product')
       return render(request, 'index.html',{'results':results,'message':message})

def index2(request):
    results = Product.objects.all()
    message=Message.objects.all()
    messages.success(request, 'All product')
    return render(request, 'indexuser.html',{'results':results,'message':message})
  
def shop_details_user(request):
     return render(request,'shop-detail-user.html')



def item_detail_user(request,pk):
    item = get_object_or_404(Product, pk=pk)
    item.views+=1
    item.save()
    item.update_price_if_expired()
    allcomments=Comment.objects.filter(product=item)
    return render(request, 'shop-detail-user.html',{'item' : item,'allcomments':allcomments})



def item_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect('home')
 






def edit_item(request, pk):
    item = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        name = request.POST.get('name')
        item_type = request.POST.get('type')
        phone= request.POST.get('phone_number')
        price = request.POST.get('price')
        date = request.POST.get('date')
        city = request.POST.get('city')
        image = request.FILES.get('image')
        weight = request.POST.get('weight')
        size = request.POST.get('size')
        origin = request.POST.get('origin')
        quantity = request.POST.get('quantity')
        description = request.POST.get('description')
        
        
        phone_pattern = r'^\+963\d{9}$'
        price = float(price)

        date_string=str(date)
        date_object = datetime.strptime(date_string, '%Y-%m-%d').date()
        difference_days = (date_object-timezone.now().date() ).days 

        if not re.match(phone_pattern, phone) or  price<=0 or  difference_days<=0 or float(weight)<=0 or int(quantity)<=0:
          
            return redirect('writecommentt',pk=item.id)


        # Update item fields
       
      
    
        if city:
             item.city = city
        if name:
              item.name = name
        if item_type:
             item.type = item_type
        if   phone:
             item.phone_number = phone
        if price:
             item.price_now = price
             item.price_previous = 0

             item.price_updated0=False
             item.price_updated1=False       
             item.price_updated2=False
             item.price_updated3=False
             item.price_updated4=False

        if date:
            item.date = date
            
        if image:
            item.image=image  # Only update if new image is uploaded
        if weight:
            item.weight=weight
        if size:
            item.size=size
        if origin:
            item.origin=origin
        if quantity:
            item.quantity=quantity
        if description:
            item.description=description

        item.save()
        item.update_price_if_expired() 
        

       
        messages.success(request, 'Product updated successfully!')
        return redirect('writecommentt', pk=item.pk)

    return redirect('writecommentt', pk=item.pk)


def add_product_view(request):
    return render(request,'addproduct.html')




def search_view_user1(request):
    query = request.GET.get('q', '')
    if query:
        results = Product.objects.filter(
            Q(name__icontains=query) | Q(type__icontains=query)
        )
    else:
        results = []
    messages.success(request, 'Search Results')
    for item in results:
                item.update_price_if_expired()
    return render(request, 'indexuser.html', {'results': results})



def search_view_seller(request):
    query = request.GET.get('q', '')
    if query:
        results = Product.objects.filter(
            Q(name__icontains=query) | Q(type__icontains=query) | Q(city__icontains=query)
        )
    else:
        results = []
    messages.success(request, 'Search Results')
    for item in results:
                item.update_price_if_expired()
    return render(request, 'index.html', {'results': results})





def search_view_user(request):
    city = request.GET.get('city', '')
    item_type = request.GET.get('type', '')

    results =Product.objects.all().order_by('-price_now', '-date')

    if city and item_type:
        results = results.filter(city__iexact=city)
  
        results = results.filter(type__icontains=item_type)
        return render(request, 'searchuser.html', {
        'results': results,
        'city': city,
        'type': item_type
    })
    
    return render(request, 'searchuser.html', {
        'results': [],
       
    })
    
