from django.urls import path
from . import views
from .views import RecipeAPI

urlpatterns=[
    path("",views.RecipeAPI.as_view()),
    path("<int:id>/",RecipeAPI.as_view())
    

]