from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Customer
from rest_framework import status
from .serializer import CustomerSerializer

# Create your views here.
class CustomerAPIView(APIView):

    def get(self,request,id=None):
          customer=Customer.objects.all()
          serializer=CustomerSerializer(customer,many=True)
          return Response(serializer.data)
    
    def post(self,request):
       serializer=CustomerSerializer(data=request.data)
       if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=201)
       return Response(serializer.errors , status=400)
    
    def put(self,request,id):
        customer=Customer.objects.get(id=id)
        serializer=CustomerSerializer(customer,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors , status=400)
    
    def delete(self,request,id):
        customer=Customer.objects.get(id=id)
        customer.delete()
        return Response(status=204)
    
class LoginAPIView(APIView):
    def post(self,request):
        print("login function")
        username = request.data.get("username")
        password = request.data.get("password")

        customer = Customer.objects.filter(username=username,password=password).first()
        if customer:
            serializer=CustomerSerializer(customer)
            return Response({"message":"successful login",'data':serializer.data},status=200)
        else:
            return Response({"message":"Invalid Login credentials"},status=401)
