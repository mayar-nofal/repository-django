from django.shortcuts import render
from django.urls import path


from .models import UserProfile, Message # Import your Message model

# Create your views here.
from django.contrib import messages
import re
from django.shortcuts import render, redirect, get_object_or_404
# Create your views here.

def message_user(request):

    return render(request,'contactuser.html')

def message_view_user(request):

 
    if request.method == 'POST':
        user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
        count=Message.objects.filter(user=user).count()
        content = request.POST.get('content')
        if content and count==0:
             Message.objects.create(
              
                user=user,
                contentt=content
                  
                
            )
             
        elif content and count!=0:
            message=Message.objects.filter(user=user).first()
            message.contentt=content
            message.save()
          
        return redirect('messageuser')  
       
    return redirect('messageuser')




def message(request):

    return render(request,'contact.html')

def message_view(request):

 
    if request.method == 'POST':
        user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
        count=Message.objects.filter(user=user).count()
        content = request.POST.get('content')
        if content and count==0:
             Message.objects.create(
              
                user=user,
                contentt=content
                  
                
            )
             
        elif content and count!=0:
            message=Message.objects.filter(user=user).first()
            message.contentt=content
            message.save()
          
        return redirect('message')  
       
    return redirect('message')


