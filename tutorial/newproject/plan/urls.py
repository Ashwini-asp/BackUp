from django.urls import path
from .views import PlanAPIView

urlpatterns=[
    path('',PlanAPIView.as_view()),
    path('<int:id>/',PlanAPIView.as_view())
]