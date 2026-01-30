from django.urls import path
from .views import create_person,Bank_Account

urlpatterns=[
    path('',create_person),
    path('Bank_Account/',Bank_Account)
]