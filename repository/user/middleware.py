from django.shortcuts import redirect
from django.urls import reverse
from .models import UserProfile 
 
class RestrictURLMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.protected_paths = [
            '/home1/',
            '/dashboard/',
            '/show/',
            '/item/',
            '/delete/',
            '/edit_item/',
            '/edit/',
            '/search/',
            '/newest/',
            '/oldest/',
         
            '/changepasswordview/',
            '/changepassword/',
            '/deleteaccountview/',
            '/deleteaccount/',
        ]

    def __call__(self, request):
        path = request.path

        # Check if path starts with any protected path
        if any(path.startswith(p) for p in self.protected_paths):
            user_id = request.session.get('user_id')

            # Not logged in
            if not user_id:
                return redirect(reverse('login'))

            # Logged in: check user role
            try:
                user = UserProfile.objects.get(id=user_id)
            except UserProfile.DoesNotExist:
                return redirect(reverse('login'))

            # If user is a 'customer', block access
            if user.role == 'customer':
                return redirect(reverse('login'))

        return self.get_response(request)






class RestrictURLMiddleware1:
    def __init__(self, get_response):
        self.get_response = get_response
        self.protected_paths = [
            '/home2/',
            '/searchuserview/',
            '/searchuser/',
            '/orderprice/',
            '/itemdetailsuser/',
            '/showuser/',
            '/changepasswordviewuser/',
        
            '/changepassworduser/',
            '/deleteaccountuserview/',
            '/deleteaccountuser/'

        ]

    def __call__(self, request):
        path = request.path

        if any(path.startswith(p) for p in self.protected_paths):
            user_id = request.session.get('user_id')

            if not user_id:
                return redirect(reverse('login'))

            try:
                user = UserProfile.objects.get(id=user_id)
            except UserProfile.DoesNotExist:
                return redirect(reverse('login'))

            # 🔁 If you want only 'customer' to access, reverse the check
            if user.role != 'customer':
                return redirect(reverse('login'))

        return self.get_response(request)  
 

 