

from .models import Comment,Product,UserProfile
from view1.models import View

# Create your views here.
from django.contrib import messages
import re
from django.shortcuts import render, redirect, get_object_or_404
# Create your views here.
def writecommentuser(request, pk):
    product = get_object_or_404(Product, pk=pk)
    user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
    
    comment = Comment.objects.filter(product=product,user=user).first()  # safer than get_object_or_404

    allcomments=Comment.objects.filter(product=product)
    
    View.objects.create(user=user,product=product)


    if comment:
         return render(request, 'editcommentindexuser.html', {'item': product,'comment': comment,'allcomments':allcomments})

    return render(request, 'shop-detail-user.html', {'item': product,'allcomments':allcomments})


def writecomment(request, pk):
    product = get_object_or_404(Product, pk=pk)
    allcomments=Comment.objects.filter(product=product)
    view=View.objects.filter(product=product).values('user','product').distinct().count()
    return render(request, 'shop-detail.html', {'item': product,'allcomments':allcomments,'view':view})


def create_comment_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    user = get_object_or_404(UserProfile, id=request.session.get('user_id'))

    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            Comment.objects.create(
                product=product,
                user=user,
                content=content
            )
         
        return redirect('writecommenttuser', pk=product.id)


def edit_comment_view(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    product = comment.product

    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            comment.content = content
            comment.save()  # Don't forget to save changes
            allcomments=Comment.objects.filter(product=product)
        return render(request, 'editcommentindexuser.html', {'item': product,'comment': comment,'allcomments':allcomments})



def comment_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    product = comment.product
    comment.delete()
    return redirect('shop_details_view', pk=product.id)
