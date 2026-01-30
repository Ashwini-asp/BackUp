from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .models import Plan
from .serializer import Planserializer

# Create your views here.
class PlanAPIView(APIView):
    def get(self,request):
        plan=Plan.objects.all()
        serializer=Planserializer(plan,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=Planserializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=201)
        return Response(serializer.data,status=400)
    
    def put(self,request,id=None):
        plan=Plan.objects.get(id=id)
        serializer=Planserializer(plan,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=400)
    
    def delete(self,request,id=None):
        plan=Plan.objects.get(id=id)
        plan.delete()
        return Response(status=204)
