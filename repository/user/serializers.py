from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile

class SingUpSerializer(serializers.ModelSerializer):
    class Meta:
        model =  UserProfile
        fields = [ 'email', 'password', 'first_name', 'last_name','role']
        extra_kwargs = {
            'first_name': {'required': True, 'allow_blank': False},
            'last_name': {'required': True, 'allow_blank': False},
            'email': {'required': True, 'allow_blank': False},
            'role': {'required': True, 'allow_blank': False},
            'password': {'write_only': True, 'required': True},
          

            
        }


class SingInSerializer(serializers.ModelSerializer):
    class Meta:
        model =  UserProfile
        fields = [ 'email', 'password', 'first_name', 'last_name','role']
        extra_kwargs = {
           
            'email': {'required': True, 'allow_blank': False},
      
            'password': {'write_only': True, 'required': True},
          

            
        }
