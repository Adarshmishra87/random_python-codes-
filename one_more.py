class Animal:
  def __init__(self):
    pass
class pet(Animal):
    pass
class Dog(pet):
  @staticmethod
  def bark():
   return "Bhow bhow!"
  


d=Dog()
d.bark()

print(d.bark())

