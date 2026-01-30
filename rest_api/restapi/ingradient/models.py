from django.db import models

# Create your models here.
class Ingradient(models.Model):
    name=models.CharField(max_length=100)
    calorie=models.CharField(max_length=100)

    def _str_(self):
        return self.name

