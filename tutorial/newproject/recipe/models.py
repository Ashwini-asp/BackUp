from django.db import models

# Create your models here.
class Recipe(models.Model):
    name=models.CharField(max_length=50)
    ingradients=models.CharField(max_length=200)
    instructions=models.TextField(max_length=500)
    calories=models.TextField(max_length=20)
    protien=models.TextField(max_length=20)
    carbs=models.CharField(max_length=20)
    fats=models.CharField(max_length=20)
    cooking_time=models.CharField()
    difficulty=models.TextField(max_length=30)
    is_vegan=models.BooleanField(default=True)

    def __str__(self):
        return self.name
