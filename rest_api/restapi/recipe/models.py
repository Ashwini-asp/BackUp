from django.db import models

# Create your models here.
class Recipe(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField(blank=True)
    ingreadients=models.TextField()
    cooking_Time=models.IntegerField(default=0)
    servings=models.IntegerField(default=1)

    def _str_(self):
        return self.title

