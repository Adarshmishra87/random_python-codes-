#all types of polymorphism we see here
#Duck typing/operator overloading
#method overriding (runtime polymorphism)
#method overloading(compile time polymorphism but it not present directly into python even it can be simulate easily)


#duck typing
class Car:
  '''Here we are using duck typing polymorphism which can run same function using different objects with different output'''
  def drive(self):
    print("car is driving")
class Bike:
  def drive(self):
    print("Bike is driving")
    
def Start_drive(Vehicle):
   Vehicle.drive()


c =Car()
b=Bike()
Start_drive(c)
Start_drive(b)

# Operator Overloading
class Car:
    '''Example of Operator Overloading: Same operator (+) behaves differently based on class implementation'''
    def __init__(self, speed):
        self.speed = speed

    # yaha '+' operator overload kar rahe hain
    def __add__(self, other):
        return self.speed + other.speed

c1 = Car(50)
c2 = Car(70)

print(c1 + c2)   #(because we overloaded + operator)


#method overriding (runtime polymorphism)

class Bird:
   def sound(self):
      print("Bird sounding")

class Sparrow:
   def sound(self):
      print("sparrow chrips")

class Crow:
   def sound(self):
      print("Crow caw")

b1=Sparrow()
b2=Crow()

for birds_sounds in (b1,b2):
   birds_sounds.sound()



#method overloading(compile time polymorphism but it not present directly into python even it can be simulate easily)

class Maths:
   def add(self,a,b=0,c=0):
      return a+b+c

m=Maths()
print(m.add(10)) #1 args
print(m.add(10,20)) #2 args
print(m.add(10,20,30)) #3 args (arguments it takes only 3 because it has given 3 parameters)
# print(m.add(10,20,30,40))#this shows error because it only take 3 paramenters
   