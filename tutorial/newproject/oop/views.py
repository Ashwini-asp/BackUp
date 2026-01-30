from django.shortcuts import render
from django.http import JsonResponse
from .models import Person

# Create your views here.
def person_view(request):
    p = Person("name", 22)
    p.friend("Mansi")
    per=p.picnic()

    return JsonResponse({
        "picnic is :" : per
    })