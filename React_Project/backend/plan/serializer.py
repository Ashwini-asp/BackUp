from rest_framework import serializers
from .models import Plan

class PlanSerializer(serializers.ModelSerializer):
    name = serializers.CharField(max_length = 100)
    duration = serializers.IntegerField(default=0)
    price = serializers.IntegerField(default=0)

    class Meta:
        model = Plan
        fields = '__all__'