from rest_framework import serializers
from .models import User

class UserSerializers(serializers.ModelSerializer):    
    class Meta:
        model=User
        fields='__all__' 

class UserLoginSerializer(serializers.Serializer):
    """Serializer for login endpoint"""
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
