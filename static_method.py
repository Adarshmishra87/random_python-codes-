class Car:
  @staticmethod
  def greet():
    print("Hello ji hello")


s2=Car()
print(s2.greet())


#another way to use static method with self and class data / variable


class Student:
  wheels=4
  def __init__(self,name):
    self.name=name

  @staticmethod

  def general_info():
    print("All cars have wheels, engines these can be driven")

# Car.general_info() #call without object
# c1=Car("BMW")
# c1.general_info() #can also be called with object but still can't use self here


#real word exmple

class temp:
  @staticmethod
  def cels(c):
    return (c*9/5)+32
  
  @staticmethod
  def fern(f):
    return (f-32)*5/9
  

print(temp.cels(0))
print(temp.fern(212))