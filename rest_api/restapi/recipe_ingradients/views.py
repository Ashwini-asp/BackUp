from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from recipe_ingradients.models import RecipeIngradients
from recipe_ingradients.serializers import Recipe_IngradientSerializers


# Create your views here.
class Recipe_IngradientAPI(APIView):

    def post(self,request):
        serializer = Recipe_IngradientSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

    def get(self,request,id=None):
        if id:
            try:
                recipe_ingradient=RecipeIngradients.objects.get(id=id)
            except recipe_ingradient.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            
            serializer=Recipe_IngradientSerializers(recipe_ingradient)
            return Response(serializer.data)
        recipe_ingradient=RecipeIngradients.objects.all()
        serializer=Recipe_IngradientSerializers(recipe_ingradient,many=True)
        return Response(serializer.data)

    def put(self, request,id):
           if id:
            try:
                recipe_ingradient=RecipeIngradients.objects.get(id=id)
            except recipe_ingradient.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            serializer=Recipe_IngradientSerializers(recipe_ingradient,data=request.data)
            if serializer.is_valid():
               serializer.save()
               return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request,id):
        if id:
            try:
                recipe_ingradient=RecipeIngradients.objects.get(id=id)
                recipe_ingradient.delete()
                return Response(status=status.HTTP_204_NO_CONTENT)
            except recipe_ingradient.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)