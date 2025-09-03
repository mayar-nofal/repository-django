from django.urls import path
from . import views
urlpatterns = [
    path('message/', views.message, name='message'),
    path('messageview/', views.message_view, name='messageview'),
    path('messageuser/', views.message_user, name='messageuser'),
    path('messageviewuser/', views.message_view_user, name='messageviewuser'),
   
]



