from django.urls import path
from .views import create_animal

urlpatterns=[
    path('',create_animal),
]