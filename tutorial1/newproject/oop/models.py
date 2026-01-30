from django.db import models

# Create your models here.
class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print(f"{name} and {age}")

    def friend(self,name2):
        self.name2=name2

    def picnic(self):
        return (f"{self.name} and {self.name2} are going together.")

class BankAccount(models.Model):
    account_holder = models.CharField(max_length=100)
    _balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            self.save()
        return amount

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            self.save()
            return amount
        else:
            raise ValueError("Invalid withdrawal amount")

    @property
    def balance(self):
        return self._balance

    def __str__(self):
        return f"Account of {self.account_holder}: ${self.balance}"