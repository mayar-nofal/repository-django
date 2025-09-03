from django.urls import path
from . import views
urlpatterns = [
    path('showdetails2commentuser/<int:pk>/', views.writecommentuser, name='writecommenttuser'),
     path('showdetails2comment/<int:pk>/', views.writecomment, name='writecommentt'),
    path('writecommentpost/<int:pk>/', views.create_comment_view, name='commentview'),
    path('editcommentpost/<int:pk>/', views.edit_comment_view, name='editcommentview'),

    path('deletecomment/<int:pk>/', views.comment_delete,name='deletecomment'),


]



