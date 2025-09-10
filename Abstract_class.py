from abc import ABC,abstractmethod


#ABC  is base class for defining abstract class method
#base class is parent class we call it .
#@abstractmethod is decorator used to define a abstract method
class Car(ABC):
  @abstractmethod
  def make_sound(self):
    return 0
  
class Rectangle(Car):
  type="Rectangle"
  size=4

  def __init__(self):
     self.length=8
     self.breadth=8


# if I don't define it will give me error because I have to define it into 
# my class Rectangle this method its complassory for me to override it otherwise it will not run file
  def make_sound(self):
    return self.length*self.breadth

  
a=Rectangle()
print(a.make_sound())