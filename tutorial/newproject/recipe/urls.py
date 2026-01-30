from django.urls import path
from .views import RecipeAPIView

urlpatterns=[
    path('',RecipeAPIView.as_view()),
    path('<int:id>/',RecipeAPIView.as_view())
]