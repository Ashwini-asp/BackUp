from django.shortcuts import render
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Recipe
from .serializer import Recipeserializer
# Create your views here.

class RecipeAPIView(APIView):

    def get(self,request):
        recipe=Recipe.objects.all()
        serializer=Recipeserializer(recipe,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=Recipeserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.errors,status=400)
    
    def put(self,request,id=None):
        recipe=Recipe.objects.get(id=id)
        serializer=Recipeserializer(recipe,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=400)
    
    def delete(self,request,id=None):
        recipe=Recipe.objects.get(id=id)
        recipe.delete()
        return Response(status=204)