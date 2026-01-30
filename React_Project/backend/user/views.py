import secrets
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import User
from .serializer import UserSerializer

# Create your views here.

class UserRegistrationAPI(APIView):
    """User registration endpoint"""
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        name = request.data.get('name', '')
        
        # Validation
        if not email or not password:
            return Response(
                {"error": "Email and password are required"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if user already exists
        if User.objects.filter(email=email).exists():
            return Response(
                {"error": "User with this email already exists"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create user
        user = User.objects.create(
            email=email,
            password=password,  # Note: Store hashed passwords in production
            name=name
        )
        
        # Generate auth token
        token = secrets.token_hex(32)
        
        return Response({
            "message": "User registered successfully",
            "user": {
                "id": user.id,
                "email": user.email,
                "name": user.name
            },
            "token": token
        }, status=status.HTTP_201_CREATED)


class UserAPI(APIView):
    def post(self,request):
        
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


    def get(self,request,id=None):
        if id:
            try:
                user= User.objects.get(id=id)
            except User.DoesNotExist:
                return Response({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            
            serializer = UserSerializer(user)
            return Response(serializer.data)
        users = User.objects.all()
        serializer = UserSerializer(users, many = True)
        return Response(serializer.data)
    
    def put(self,request,id):
        try:
            user= User.objects.get(id=id)
        except User.DoesNotExist:
            return Response({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            
        serializer = UserSerializer(user, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
    def delete(self,request,id):
        try:
            user= User.objects.get(id=id)
        except User.DoesNotExist:
            return Response({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
        user.delete()
        return Response({"message":"Deleted"},status=status.HTTP_204_NO_CONTENT)

class LoginAPI(APIView):
    """Simple login endpoint that accepts POST with {"email": "...", "password": "..."} and returns the user with auth token.
    This matches the simple plaintext password field in the User model. Replace with proper authentication and password hashing in production.
    """
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        if not email or not password:
            return Response({"error": "Email and password required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_404_NOT_FOUND)

        # plaintext comparison because model stores password as plain text
        if user.password != password:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        # Generate auth token
        token = secrets.token_hex(32)
        
        serializer = UserSerializer(user)
        return Response({
            "token": token,
            "email": user.email,
            "name": getattr(user, 'name', ''),
            "user": serializer.data
        })









