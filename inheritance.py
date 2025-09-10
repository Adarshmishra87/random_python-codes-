class Car:
  def __init__(self,name):
    self.name=name

  
class child(Car):
  def __init__(self,name,roll):
    super().__init__(name)
    self.roll=roll

s1=child("BMW",87)
print(s1.name,s1.roll)


#simmple inheritance

class Animal:
  def cat(self):
    print("Meow")

class child(Animal):
  def cat(self):
    print("Bhow bhow")

c1=Animal()
c1.cat()

d=child()
d.cat()