from django.urls import path

from recipe_ingradients.views import Recipe_IngradientAPI


urlpatterns=[
    path("",Recipe_IngradientAPI.as_view()),
    path("<int:id>/",Recipe_IngradientAPI.as_view())
    

]