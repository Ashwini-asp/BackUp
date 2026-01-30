from django.shortcuts import render
from django.http import JsonResponse
from .models import Animal
# Create your views here.

def create_animal(request):
    a=Animal()
    res=a.speak()
    return JsonResponse({
        "result":res
    })