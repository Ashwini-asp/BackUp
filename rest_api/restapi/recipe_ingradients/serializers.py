from rest_framework import serializers

from recipe_ingradients.models import RecipeIngradients


class Recipe_IngradientSerializers(serializers.ModelSerializer):
    recipe=serializers.CharField(max_length=100)
    ingradient=serializers.CharField(max_length=100)
    
    
    
    class Meta:
        model = RecipeIngradients
        fields='__all__'

