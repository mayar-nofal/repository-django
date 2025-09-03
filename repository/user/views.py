from django.shortcuts import render

from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
# Create your views here.
from product.models import Product
from django.core.mail import send_mail
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import UserProfile # or your custom user model
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm

from django.contrib import messages
from .models import UserProfile
from django.contrib.auth.hashers import check_password
import random
from django.contrib.auth import logout
from cart1.models import Cart1

from django.contrib.auth.models import User
from temp.models import Temp


def login_va(request):
    if request.method == 'POST':
        email = request.POST.get('email').strip()
        password = request.POST.get('password')

        try:
            user = UserProfile.objects.get(email=email)
        except UserProfile.DoesNotExist:
            messages.error(request, 'User with this email does not exist.')
            return render(request, 'login.html')

        # Check password manually (since you're not using Django's User model)
        if password==user.password and user.role=='seller':
            # Log in manually (store ID in session, etc.)
            request.session['user_id'] = user.id
       
       
          

            return redirect('home1')
        
        if password==user.password and user.role=='customer':
            # Log in manually (store ID in session, etc.)
            request.session['user_id'] = user.id
            return redirect('home2')
  # Or wherever you want to go
        else:
            messages.error(request, 'Invalid password')
            return render(request, 'login.html', {
        'email': email
     
    })


    return render(request, 'login.html')

def logout_va(request):
    # Manually remove session data
    if 'user_id' in request.session:
        del request.session['user_id']

    # Optionally clear all session data
    # request.session.flush()

    return redirect('login')  # Redirect to login page after logout


def generate_verification_code():
    return str(random.randint(100000, 999999))

inform={}
def register_va(request):
    if request.method == 'POST' :
        inform['first_name']= request.POST.get('first_name', '').strip()
       # inform['firstname']=first_name
        inform['second_name'] = request.POST.get('last_name', '').strip()
       # inform['lastname']=last_name
        inform['email'] = request.POST.get('email', '').strip()
       # inform['email']=email
        inform['password'] = request.POST.get('password', '')
        inform['password2'] = request.POST.get('password2', '')
        inform['role'] = request.POST.get('role', 'Admin')

        if inform['password'] != inform['password2']:
            messages.error(request, "Passwords do not match.")
        elif UserProfile.objects.filter(email=inform['email']).exists():
            messages.error(request, "Email already exists.")

        else:
            # Save the user (note: should hash the password in production)
             return send_verification_email(request)
           
           # return render(request, 'verfication.html')
          #  UserProfile.objects.create(
            ##    first_name=first_name,
               ## last_name=last_name,
            #    email=email,
              ##  password=password,
              #  role=role
           ## )
            #messages.success(request, "Registration successful.")
           # return redirect('login')  # redirect after successful registration
            

    # Always return the template in case of GET or failed POST
    return render(request, 'register.html')




def send_verification_email(request):
    
     if request.method == 'POST':
        email = request.POST.get('email')
        code = generate_verification_code()

        request.session['verification_code'] = code
        request.session['verify_email'] = email

        request.session['user_data'] = {
       'first_name': request.POST.get('first_name', '').strip(),
       'last_name': request.POST.get('last_name', '').strip(),
       'email': request.POST.get('email', '').strip(),
       'password': request.POST.get('password', ''),
       'role': request.POST.get('role', 'Admin'),
     }

        subject = 'Your Verification Code'
        message = f'Your verification code is: {code}'
        from_email = 'rimanofal70@gmail.com'
        recipient_list = [email]
        send_mail(subject, message, from_email, recipient_list)
        messages.success(request, 'Verification code sent to your email.')
        return render(request, 'verfication.html', {
        'email': email
     
    })
     return render(request, 'verfication.html') 
     
   

 
def send_again(request):
    
    if request.method == 'GET':
        email = request.GET.get('email')
        code = generate_verification_code()

        request.session['verification_code'] = code
        request.session['verify_email'] = email

       

        subject = 'Your Verification Code'
        message = f'Your verification code is: {code}'
        from_email = 'rimanofal70@gmail.com'
        recipient_list = [email]
        send_mail(subject, message, from_email, recipient_list)
        messages.success(request, 'Verification code sent to your email.')
        return render(request, 'verfication.html', {
        'email': email
     
    })
 
    return render(request, 'verfication.html')
         
def verify_code(request):
    if request.method == 'POST':
        entered_code = request.POST.get('code')
        correct_code = request.session.get('verification_code')

        if entered_code == correct_code:
            messages.success(request, 'Email verified successfully!')
            user_data = request.session.get('user_data', {})
    
            new_user= UserProfile.objects.create(
            first_name=user_data.get('first_name', ''),
            last_name=user_data.get('last_name', ''),
            email=user_data.get('email', ''),
            password=user_data.get('password', ''),
            role=user_data.get('role', 'Admin')
           )
           
            Cart1.objects.create(user=new_user)

            return redirect('login')
        else:
           messages.error(request, 'Invalid verification code.')

    return render(request, 'verfication.html')









def send_verification_email_reset(request):
    
     if request.method == 'GET':
        email = request.GET.get('email')
        code = generate_verification_code()

        request.session['verification_code'] = code
        request.session['verify_email'] = email

       

        subject = 'Your Verification Code'
        message = f'Your verification code is: {code}'
        from_email = 'rimanofal70@gmail.com'
        recipient_list = [email]
        send_mail(subject, message, from_email, recipient_list)
        messages.success(request, 'Verification code sent to your email.')
        return render(request, 'verifreset.html', {
        'email': email
     
    })
 
     return render(request, 'verifreset.html')

def verify_code_reset(request):
    if request.method == 'POST':
        entered_code = request.POST.get('code')
        correct_code = request.session.get('verification_code')
        email = request.session.get('verify_email')

        user = get_object_or_404(UserProfile, email=email)

        if entered_code == correct_code:
            messages.success(request, 'Email verified successfully!')
            return redirect('resetpassword', pk=user.pk)
        else:
            messages.error(request, 'Invalid verification code.')

    return render(request, 'verifreset.html')


def reset_password(request, pk):
    user = get_object_or_404(UserProfile, pk=pk)

    if request.method == 'POST':
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        if password != password2:
            messages.error(request, "Passwords do not match.")
            return render(request, 'passwordreset.html', {'user': user})

        # Use this if UserProfile extends AbstractUser/User
        user.password=password
        user.save()

        messages.success(request, "Password reset successfully.")
        return redirect('login')  # or render login page

    return render(request, 'passwordreset.html', {'user': user})
    
    
 
def send_again_reset(request):
    
    if request.method == 'GET':
        email = request.GET.get('email')
        code = generate_verification_code()

        request.session['verification_code'] = code
        request.session['verify_email'] = email

       

        subject = 'Your Verification Code'
        message = f'Your verification code is: {code}'
        from_email = 'rimanofal70@gmail.com'
        recipient_list = [email]
        send_mail(subject, message, from_email, recipient_list)
        messages.success(request, 'Verification code sent to your email.')
        return render(request, 'verifreset.html', {
        'email': email
     
    })


def change_password(request):

    if request.method == 'POST' :
    
       password = request.POST.get('password').strip()
       newpassword=request.POST.get('newpassword').strip()
       newpasswordagain=request.POST.get('newpasswordagain').strip()
       user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
       if user.password != password:
           messages.success(request, 'your password is not correct')
           return render(request, 'changepassword.html')
       if newpassword != newpasswordagain:
           messages.success(request, 'your password is not equal')
           return render(request, 'changepassword.html')
       user.password=newpassword
       user.save()
       messages.success(request, 'your password has changed successfully')
       return render(request, 'changepassword.html')
    



def change_password_user(request):

    if request.method == 'POST' :
    
       password = request.POST.get('password').strip()
       newpassword=request.POST.get('newpassword').strip()
       newpasswordagain=request.POST.get('newpasswordagain').strip()
       user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
       if user.password != password:
           messages.success(request, 'your password is not correct')
           return render(request, 'changepassworduser.html')
       if newpassword != newpasswordagain:
           messages.success(request, 'your password is not equal')
           return render(request, 'changepassuser.html')
       user.password=newpassword
       user.save()
       messages.success(request, 'your password has changed successfully')
       return render(request, 'changepassuser.html')
    return render(request, 'changepassuser.html')

def change_password_user_view(request):
    return render(request, 'changepassuser.html')



def change_password(request):

    if request.method == 'POST' :
    
       password = request.POST.get('password').strip()
       newpassword=request.POST.get('newpassword').strip()
       newpasswordagain=request.POST.get('newpasswordagain').strip()
       user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
       if user.password != password:
           messages.success(request, 'your password is not correct')
           return render(request, 'changepassworduser.html')
       if newpassword != newpasswordagain:
           messages.success(request, 'your password is not equal')
           return render(request, 'changepass.html')
       user.password=newpassword
       user.save()
       messages.success(request, 'your password has changed successfully')
       return render(request, 'changepass.html')
    return render(request, 'changepass.html')

def change_password_user_view(request):
    return render(request, 'changepassuser.html')

def change_password_view(request):
    return render(request, 'changepass.html')


def delete_account_user_view(request):
    return render(request, 'deleteuser.html')



def delete_account_view(request):
    return render(request, 'delete.html')



def delete_account_user(request):
  
    user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
    user.delete()
    messages.success(request, "Your account has been deleted.")
    return redirect('register')  # or your login page




def delete_account(request):
        user = get_object_or_404(UserProfile, id=request.session.get('user_id'))
        user.delete()
        messages.success(request, "Your account has been deleted.")
        return redirect('register')  # or your login page

    


def reset(request):
    

     return render(request, 'reset.html')


def register(request):
    

     return render(request, 'register.html')



def login(request):
  
     return render(request, 'login.html')




def home(request):
    

    if 'user_id' in request.session:
        return render(request, 'home.html')
    else:
        return redirect('login')
    



#api
from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password
from rest_framework.decorators import api_view ,permission_classes
from .serializers import SingUpSerializer


"""
@api_view(['POST'])

def register_api(request):
 
    
    user=SingUpSerializer(data=request.data)
    if user.is_valid():
        if not  UserProfile.objects.filter(email=request.data['email']).exists():
            if request.data['password']==request.data['password2']:

             
                return send_verification_email_api(request)
         
        else :
            return Response({'error':'this email already exists'},status=status.HTTP_400_BAD_REQUEST)
    else:
         return Response(user.errors)





d={}

def send_verification_email_api(request):
        
   
        d["email"] = request.data['email']
        d["first_name"]=request.date['fist_name']
        d["last_name"]=request.date['last_name']
        d["password"]=request.date['password']
        d["role"]=request.date['role']
        d["code"] = generate_verification_code()

    
    
        subject = 'Your Verification Code'
        message = f'Your verification code is: {d['code']}'
        from_email = 'rimanofal70@gmail.com'
        recipient_list = d["email"]
        send_mail(subject, message, from_email, recipient_list)
        return Response({'message':'the code was sent'})
       
 
def vericate_code_api(request):
    if request.data['code']==d["code"]:
            UserProfile.objects.create(
            first_name=d['first_name'],
            last_name=d['last_name'],
            email=d['email'],
            password=d['password'],
            role=d['role'] )
          
            return Response({'message':'the accout is created'})
           
    
    return Response({'message':'the code is wrong'})
             




 
def send_again_api(request):
    

     
        code = generate_verification_code()


        subject = 'Your Verification Code'
        message = f'Your verification code is: {code}'
        from_email = 'rimanofal70@gmail.com'
        recipient_list = d['email']
        send_mail(subject, message, from_email, recipient_list)
        return Response({'message':'the code was sent'})
       
  
"""
  

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.mail import send_mail
from .models import  UserProfile
from .serializers import SingUpSerializer
from temp.models import Temp



@api_view(['POST'])
def register_api(request):
    serializer = SingUpSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    password2 = request.data.get('password2')

    # Check if passwords match
    if password != password2:
        return Response({'error': 'Passwords do not match'}, status=status.HTTP_400_BAD_REQUEST)

    # Check if a user with this email already exists
    if User.objects.filter(email=email).exists():
        return Response({'error': 'This email already exists'}, status=status.HTTP_400_BAD_REQUEST)
    try:
        # Correctly unpack the tuple returned by get_or_create
        temp_obj, created = Temp.objects.get_or_create(email=email)
        
        # Hash the password before saving - this is a great security practice!
        hashed_password = make_password(password)

        temp_obj.first_name = serializer.validated_data.get('first_name')
        temp_obj.last_name = serializer.validated_data.get('last_name')
        temp_obj.password = hashed_password
        temp_obj.role = serializer.validated_data.get('role')
        temp_obj.verification_code = generate_verification_code()
        
        # Save the changes to the database
        temp_obj.save()

    except Exception:
        # Handle potential database errors
        return Response({'error': 'Failed to create or update temporary record.'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    # Send the verification email
    subject = 'Your Verification Code'
    message = f'Your verification code is: {temp_obj.verification_code}'
    from_email = 'rimanofal70@gmail.com'
    recipient_list = [email]
    send_mail(subject, message, from_email, recipient_list)

    return Response({'message': 'Verification code sent to your email.'}, status=status.HTTP_200_OK)












@api_view(['POST'])
def verify_code_api(request):
 
    email = request.data.get('email')
    code = request.data.get('code')

    if not email or not code:
        return Response({'error': 'Email and code are required.'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # Find the single temporary user record
        temp_user = Temp.objects.get(email=email, verification_code=code)
    except Temp.DoesNotExist:
        # Return an error if no matching record is found
        return Response({'error': 'Invalid verification code or email.'}, status=status.HTTP_400_BAD_REQUEST)

    # Hash the password before creating the final user profile
    # This is a critical security step!
    hashed_password = make_password(temp_user.password)

    # Create the final user profile using the data from the temporary record
    UserProfile.objects.create(
        first_name=temp_user.first_name,
        last_name=temp_user.last_name,
        email=temp_user.email,
        username=temp_user.email,
        password=hashed_password,  # Use the hashed password
        role=temp_user.role
    )

    # Clean up the temporary record
    temp_user.delete()
    
    return Response({'message': 'Account successfully created.'}, status=status.HTTP_201_CREATED)

@api_view(['POST'])
def resend_code_api(request):
    
    #Resends a new verification code.
    
    email = request.data.get('email')
    if not email:
        return Response({'error': 'Email is required.'}, status=status.HTTP_400_BAD_REQUEST)

    # Find the temporary user record
    try:
        user_pending = Temp.objects.get(email=email)
    except Temp.DoesNotExist:
        return Response({'error': 'No pending registration found for this email.'}, status=status.HTTP_404_NOT_FOUND)
    
    # Generate a new code and save it
    new_code = generate_verification_code()
    user_pending.verification_code = new_code
    user_pending.save()
    
    # Send the new code via email
    subject = 'Your New Verification Code'
    message = f'Your new verification code is: {new_code}'
    from_email = 'rimanofal70@gmail.com'
    recipient_list = [email]
    send_mail(subject, message, from_email, recipient_list)

    return Response({'message': 'A new code has been sent.'}, status=status.HTTP_200_OK)
  



from rest_framework.permissions import IsAuthenticated






@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
  
    return Response({'message': 'lll.'})


