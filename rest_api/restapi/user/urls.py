from django.urls import path
from . import views
from .views import UserAPI
from .views import UserLoginAPI

urlpatterns=[
    path("",views.UserAPI.as_view()),
    path("<int:id>/",UserAPI.as_view()),
    path("login/",UserLoginAPI.as_view())
]