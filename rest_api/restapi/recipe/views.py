from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Recipe
from .serializer import RecipeSerializers

# Create your views here.
class RecipeAPI(APIView):

    def post(self,request):
        serializer=RecipeSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

    def get(self,request,id=None):
        if id:
            try:
                recipe=recipe.objects.get(id=id)
            except recipe.DoseNotExist:
                return Response ({"errors":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            
            serializer=RecipeSerializers(recipe)
            return Response(serializer.data)
        recipe=Recipe.objects.all()
        serializer=RecipeSerializers(recipe,many=True)
        return Response(serializer.data)

    def put(self, request,id):
           if id:
            try:
                recipe=Recipe.objects.get(id=id)
            except recipe.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            serializer=RecipeSerializers(recipe,data=request.data)
            if serializer.is_valid():
               serializer.save()
               return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request,id):
        if id:
            try:
                recipe=Recipe.objects.get(id=id)
                recipe.delete()
                return Response(status=status.HTTP_204_NO_CONTENT)
            except recipe.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
# Create your views here.
