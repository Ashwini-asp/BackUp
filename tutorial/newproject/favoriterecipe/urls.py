from django.urls import path
from .views import FavoriterecipeAPIView

urlpatterns=[
    path('',FavoriterecipeAPIView.as_view()),
    path('<int:id>/',FavoriterecipeAPIView.as_view())
]