class Car:
  pass

class Cat(Car):
  pass

d=Cat()
print(isinstance(d,Car))
print(isinstance(d,Cat))
print(isinstance(d,object))
print(isinstance(5,int))
print(isinstance(45.10,float))
print(isinstance("sad",str))
print(isinstance([1,2,3],list))