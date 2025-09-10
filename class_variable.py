class Car:
  wheels=4 #class variable
  def __init__(self,name):
    self.name=name

s1=Car("War")
s2=Car("BMW")

print(s1.name,s1.wheels)
print(s2.name,s2.wheels)



#change into class variable

Car.wheels=6
print(s1.wheels,s2.wheels)

#one more way without changing class variable only change into instances

s1.wheels=98
print(s1.wheels)


#count example for better class variable useful

class Student:
  count=0
  def __init__(self,name):
    self.name=name
    Student.count+=1

s1=Student("A")
s2=Student("B")
s3=Student("C")

print("Total no of objects are created till now: ",Student.count)