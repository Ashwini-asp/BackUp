from django.db import models

# Create your models here.
class RecipeIngradients(models.Model):
    recipe=models.CharField(max_length=100)
    ingradient=models.CharField(max_length=100)

    def _str_(self):
        return self.recipe

