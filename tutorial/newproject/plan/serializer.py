from .models import Plan
from rest_framework import serializers

class Planserializer(serializers.ModelSerializer):

    class Meta:
        model=Plan
        fields='__all__'