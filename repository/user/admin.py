from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import UserProfile

# Unregister the default UserAdmin
admin.site.unregister(User)

# Now register your custom admin class
@admin.register(User)
class NewAdmin(UserAdmin):
    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        is_superuser = request.user.is_superuser
        if not is_superuser:
            form.base_fields['username'].disabled = True
        return form
    

admin.site.register(UserProfile)

class PersonAdmin(NewAdmin):
    list_display=("last_name","first_name")
