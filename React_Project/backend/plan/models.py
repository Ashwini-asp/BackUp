from django.db import models

# Create your models here.
class Plan(models.Model):
    name = models.CharField(max_length = 100)
    duration = models.IntegerField(default=0)
    price = models.IntegerField(default=0)

    def __str__(self):
        return self.name