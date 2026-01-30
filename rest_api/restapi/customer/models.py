from django.db import models

# Create your models here.
class Customer(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.CharField(max_length=10)
    address=models.CharField(max_length = 1000)
    created_dt=models.CharField()
    def _str_(self):
        return self.name
    

