from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Plan
from .serializer import PlanSerializers

# Create your views here.
class PlanAPI(APIView):

    def post(self,request):
        serializer=PlanSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        return Response(serializer.error , status=status.HTTP_404_BAD_REQUEST)

    def get(self,request,id=None):
        if id:
            try:
                plan=Plan.objects.get(id=id)
            except plan.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            
            serializer=PlanSerializers(plan)
            return Response(serializer.data)
        plan=Plan.objects.all()
        serializer=PlanSerializers(plan,many=True)
        return Response(serializer.data)

    def put(self, request,id):
           if id:
            try:
                plan=Plan.objects.get(id=id)
            except plan.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
            serializer=PlanSerializers(plan,data=request.data)
            if serializer.is_valid():
               serializer.save()
               return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_404_BAD_REQUEST)

    def delete(self, request,id):
        if id:
            try:
                plan=Plan.objects.get(id=id)
                plan.delete()
                return Response(status=status.HTTP_204_NO_CONTENT)
            except plan.DoseNotExist:
                return Response ({"error":"Not Found"},status=status.HTTP_404_NOT_FOUND)
