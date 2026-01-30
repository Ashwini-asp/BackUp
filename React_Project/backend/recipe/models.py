from django.db import models

# Create your models here.
class Recipe(models.Model):
    CATEGORY_CHOICES = (
        ('veg', 'Vegetarian'),
        ('non-veg', 'Non-Vegetarian'),
        ('vegan', 'Vegan'),
    )
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    ingredients = models.TextField(blank=True)
    cooking_time = models.IntegerField(default=0)
    servings = models.IntegerField(default=1)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='veg')

    def __str__(self):
        return self.title
