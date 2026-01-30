from django.db import models

# Create your models here.
class Animal(models.Model):
    name=models.CharField(max_length=15)

    def speak(self):
        return "Animal speaks."
    
class Dog(Animal):
    breeds=models.CharField(max_length=100)

    def speak(self):
        return "dog barking."   

class cat(Animal):
    color=models.CharField(max_length=20)

    def speak(self):
        return "cat meow"
    






