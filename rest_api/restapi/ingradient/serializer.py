from rest_framework import serializers

from ingradient.models import Ingradient


class IngradientsSerializer(serializers.ModelSerializer):
    name=serializers.CharField(max_length=100)
    calorie=serializers.CharField(max_length=100)
    
    class Meta:
        model=Ingradient
        fields='__all__'
        


