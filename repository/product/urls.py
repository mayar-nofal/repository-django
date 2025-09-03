from django.urls import path
from . import views

urlpatterns = [
    path('home1/', views.home, name='home'),
    path('logout/', views.home, name='logout'),
    path('register/', views.register, name='register'),
   # path('registerval/', views.register_va, name='register_val'),
    path('login/', views.login, name='login'),
  #  path('loginval/', views.login_va, name='login_val'),

   # path('verification/', views.verif, name='verification'),
   # path('verificat/', views.verify_code, name='verificate'),
  #  path('verificateemail/', views.send_verification_email,name='verificate_email'),
  #  path('send/', views.send_again,name='sendagain'),
 #   path('home/', views.home,name='home'),
    path('logout/', views.logout_va,name='logo'),
    path('addproduct_va/', views.add_product,name='add_product_post'),

   
    path('edit/<int:pk>/', views.edit_item, name='edite'),
    path('search/', views.search_view_seller, name='search'),
    
    path('item_delete/<int:pk>/', views.item_delete, name='item_delete'),
    path('add_product/', views.add_product_view, name='add_product'),


  
 
    path('home1/', views.index,name='home1'),
    path('shop_details_view_user/<int:pk>', views.item_detail_user,name='shop_details_view'),
    path('home2/', views.index2,name='home2'),
    path('searchuserview/', views.search_view_user,name='searchuserview'),
    path('searchuser/', views.search_view_user1,name='searchuser'),

    path('itemdetailsuser/<int:pk>/', views.item_detail_user,name='itemdetailsuser'),]



