
# Create your models here.
class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print(f"{name} and {age}")

    def friend(self,name2):
        self.name2=name2

    def picnic(self):
        print (f"{self.name} and {self.name2} are going together.")
    
def run():
    p=Person("Ashwini",22)
    p.friend("Manasi")
    p.picnic()

    
