from django.urls import path
from . import views
from .views import CustomerApi

urlpatterns=[
    path("",views.CustomerApi.as_view()),
    path('<int:id>/',CustomerApi.as_view())
]




