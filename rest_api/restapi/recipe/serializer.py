from rest_framework import serializers
from .models import Recipe
class RecipeSerializers(serializers.ModelSerializer):
    title=serializers.CharField(max_length=100)
    description=serializers.CharField(max_length=100,allow_blank=True)
    ingreadients=serializers.CharField()
    cooking_Time=serializers.IntegerField(default=0)
    servings=serializers.IntegerField(default=1)

    class Meta:
        model=Recipe
        fields='__all__'
