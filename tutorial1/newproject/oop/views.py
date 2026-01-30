from django.shortcuts import render
from django.http import JsonResponse
from .models import Person,BankAccount

# Create your views here.

def create_person(request):
    p=Person("Ashwini",22)
    p.friend("Manasi")
    pic=p.picnic()
    return JsonResponse({"pic":pic})

def Bank_Account(request):
    b=BankAccount(1,18000)
    add=b.deposit(5000)
    bal=b.withdraw(2000)
    return JsonResponse({
        "My Current Balance":add,
        "Withdrawal Amount":bal
    })