from rest_framework import serializers
from .models import Plan

class PlanSerializers(serializers.ModelSerializer):
    name=serializers.CharField(max_length=100)
    price=serializers.DecimalField(max_digits=8,decimal_places=2)
    duration=serializers.DurationField()

    class Meta:
        model=Plan
        fields='__all__'



