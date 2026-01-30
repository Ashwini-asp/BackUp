from django.urls import path
from . import views

urlpatterns = [
    path('', views.ChatAPI.as_view()),
    path('<str:session_id>/', views.DeleteSessionAPI.as_view()),
]

