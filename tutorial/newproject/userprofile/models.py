from django.db import models

# Create your models here.
class Userprofile(models.Model):
    name=models.CharField(max_length=20)
    username=models.CharField(max_length=20,unique=True)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=15,unique=True)
    diet_preference=models.TextField(max_length=100)
    goal=models.TextField(max_length=100)
    daily_calories=models.CharField(max_length=20)
    allergies=models.TextField(max_length=100)
    dark_mode=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
