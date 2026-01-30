from rest_framework import serializers
from .models import Favoriterecipe

class Favoriteserializer(serializers.ModelSerializer):

    class Meta:
        model=Favoriterecipe
        fields='__all__'