from django.shortcuts import redirect
from django.urls import reverse
from user.models import UserProfile 


 


class RestrictURLMiddleware1:
    def __init__(self, get_response):
        self.get_response = get_response
        self.protected_paths = [
            '/addtocart/',
            '/item_cart_edit/',
            '/item_cart_delete/',
            '/showmycart/',
          
           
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
    

