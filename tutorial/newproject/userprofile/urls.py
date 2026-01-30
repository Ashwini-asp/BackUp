from django.urls import path
from .views import UserprofileAPIView

urlpatterns=[
    path('',UserprofileAPIView.as_view()),
    path('<int:id>/',UserprofileAPIView.as_view())
]