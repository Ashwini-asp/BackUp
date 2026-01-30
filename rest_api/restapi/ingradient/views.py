
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from ingradient.models import Ingradient

from .serializer import IngradientsSerializer

# Create your views here.
class IngradientsApi(APIView):
    def post(self,request):
        serializer=IngradientsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        return Response(serializer.error , status=status.HTTP_400_BAD_REQUEST)
         
    def get(self,request,id=None):
        if id:
            try:
                ingradients=Ingradient.objects.get(id=id)
            except Ingradient.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            
            serializer=IngradientsSerializer(ingradients)
            return Response(serializer.data)
        ingradients=Ingradient.objects.all()
        serializer=IngradientsSerializer(ingradients,many=True)
        return Response(serializer.data)

    def put(self, request,id):
           if id:
            try:
                ingradients=Ingradient.objects.get(id=id)
            except Ingradient.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            serializer=IngradientsSerializer(ingradients,data=request.data)
            if serializer.is_valid():
               serializer.save()
               return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request,id):
        if id:
            try:
                ingradients=Ingradient.objects.get(id=id)
            except Ingradient.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            ingradients.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
      
                
                





            



    

         