from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializer import UserSerializers,UserLoginSerializer

# Create your views here.
class UserAPI(APIView):

    def post(self,request):
        serializer=UserSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

    def get(self,request,id=None):
        if id:
            try:
                user=User.objects.get(id=id)
            except user.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            
            serializer=UserSerializers(user)
            return Response(serializer.data)
        user=User.objects.all()
        serializer=UserSerializers(user,many=True)
        return Response(serializer.data)

    def put(self, request,id):
           if id:
            try:
                user=User.objects.get(id=id)
            except user.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            serializer=UserSerializers(user,data=request.data)
            if serializer.is_valid():
               serializer.save()
               return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request,id):
        if id:
            try:
                user=User.objects.get(id=id)
                user.delete()
                return Response(status=status.HTTP_204_NO_CONTENT)
            except user.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            
class UserLoginAPI(APIView):
    """API endpoint for user login"""
    
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            password1 = serializer.validated_data['password']
            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist:
                return Response(
                    {"message": "Invalid email or password"}, 
                    status=status.HTTP_401_UNAUTHORIZED
                )
            
            # Check password
            if User.objects.get(password=password1):
                return Response({
                    "id": user.id,
                    "name": user.name,
                    "email": user.email,
                    "message": "Login successful"
                }, status=status.HTTP_200_OK)
            else:
                return Response(
                    {"message": "Invalid email or password1"}, 
                    status=status.HTTP_401_UNAUTHORIZED
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

