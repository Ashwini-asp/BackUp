from django.urls import path
from .views import person_view

urlpatterns=[
    path('',person_view),
]