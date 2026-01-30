from django.db import models

# Create your models here.
class Favoriterecipe(models.Model):
    recipe_name=models.CharField(max_length=100)
    recipe_content=models.CharField(max_length=300)
    calories=models.IntegerField()
    user=models.CharField(max_length=20)

    def __str__(self):
        return self.recipe_name
