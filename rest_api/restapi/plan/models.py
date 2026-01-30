from django.db import models

# Create your models here.
class Plan(models.Model):
    name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=8,decimal_places=2)
    duration=models.DurationField()

    def _str_(self):
        return self.name