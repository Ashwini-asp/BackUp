from django.shortcuts import render
from .models import Favoriterecipe
from .serializer import Favoriteserializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
class FavoriterecipeAPIView(APIView):
    def get(self,request):
        favoriterecipe=Favoriterecipe.objects.all()
        serializer=Favoriteserializer(favoriterecipe,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=Favoriteserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
    
    def put(self,request,id=None):
        favoriterecipe=Favoriterecipe.objects.get(id=id)
        serializer=Favoriteserializer(favoriterecipe,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
    
    def delete(self,request,id=None):
        favoriterecipe=Favoriterecipe.objects.get(id=id)
        favoriterecipe.delete()
        return Response(status=204)