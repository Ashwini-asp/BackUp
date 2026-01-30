from django.db import models

# Create your models here.
class Plan(models.Model):
    name=models.CharField(max_length=15)
    price=models.IntegerField()
    api_call=models.CharField(max_length=100)
    duration=models.CharField()
    is_active=models.BooleanField(True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name