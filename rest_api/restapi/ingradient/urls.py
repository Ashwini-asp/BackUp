from django.urls import path
from . import views
from .views import IngradientsApi

urlpatterns=[
    path("",views.IngradientsApi.as_view()),
    path('<int:id>/',IngradientsApi.as_view())
]




