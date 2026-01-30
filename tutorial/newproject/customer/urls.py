from django.urls import path
from .views import CustomerAPIView,LoginAPIView

urlpatterns=[
    path('',CustomerAPIView.as_view()),
    path('<int:id>/',CustomerAPIView.as_view()),
    path('login/',LoginAPIView.as_view())
]