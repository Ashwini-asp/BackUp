from django.shortcuts import render
from .serializer import Userprofileserializer
from .models import Userprofile
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
class UserprofileAPIView(APIView):
    def get(self,request):
        user=Userprofile.objects.all()
        serializer=Userprofileserializer(user,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=Userprofileserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
    
    def put(self,request,id=None):
        user=Userprofile.objects.get(id=id)
        serializer=Userprofileserializer(user,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=400)
    
    def delete(self,request,id=None):
        user=Userprofile.objects.get(id=id)
        user.delete()
        return Response(status=204)