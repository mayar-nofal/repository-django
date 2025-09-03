from django.urls import path
from . import views
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView

 

urlpatterns = [
    path('register/', views.register, name='register'),
    path('registerval/', views.register_va, name='register_val'),
    path('login/', views.login, name='login'),
    path('loginval/', views.login_va, name='login_val'),

    path('verificat/', views.verify_code, name='verificate'),
    path('verificateemail/', views.send_verification_email,name='verificate_email'),
    path('send/', views.send_again,name='sendagain'),
    path('reset/', views.send_verification_email_reset,name='reset'),
    path('resetpassword/<int:pk>/', views.reset_password,name='resetpassword'),
    path('verificat_reset/', views.verify_code_reset,name='verificat_reset'),
    path('logout/', views.logout_va,name='logo'),
    path('sendagainreset/', views.send_again_reset,name='sendagainreset'),
    path('changepasswordview/', views.change_password_view,name='changepasswordview'),
    path('changepasswordviewuser/', views.change_password_user_view,name='changepasswordviewuser'),
    path('changepassword/', views.change_password,name='changepassword'),
    path('changepassworduser/', views.change_password_user,name='changepassworduser'),
    

    path('deleteaccountuserview/', views.delete_account_user_view,name='deleteaccountuserview'),
    path('deleteaccountview/', views.delete_account_view,name='deleteaccountview'),
    

    

     path('deleteaccountuser/', views.delete_account_user,name='deleteaccountuser'),
    path('deleteaccount/', views.delete_account,name='deleteaccount'),
    
    

  #  path('deleteaccount/', views.schedule_account_deletion,name='deleteaccount'),


  #api
    path('registerapi/', views.register_api),
    path('verifycodeapi/', views.verify_code_api),
    path('resendcodeapi/', views.resend_code_api),
     path('current_user_api/', views.current_user),
     path('loginapi/', TokenObtainPairView.as_view()),


]


