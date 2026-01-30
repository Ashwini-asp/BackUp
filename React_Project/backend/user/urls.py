from django.urls import path
from . import views
from .views import UserAPI, LoginAPI, UserRegistrationAPI

urlpatterns = [
    path("", UserAPI.as_view()),
    path("<int:id>/", UserAPI.as_view()),
    path("login/", LoginAPI.as_view()),
    path("register/", UserRegistrationAPI.as_view()),
]
