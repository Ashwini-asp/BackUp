from django.db import models

# Create your models here.
class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print(f"name:{name} and age:{age}")


    def friend(self,name2):
        self.name2=name2

    def picnic(self):
        return f"{self.name} and {self.name2} are going togather."

# def run():
#     p=Person('Ashwini',22)
#     p.friend("Manasi")
#     p.picnic()