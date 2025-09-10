#public access
class Car:
    '''For Public Access'''
    def __init__(self,name):
      self.name=name
    

c1=Car("Adarsh")
print(c1.__doc__)
print(c1.name)
    
#protected access

class Car:
  '''For Protected Access'''
  def __init__(self,name):
    self._name=name
  
#one way to use protected access there are also one more style
  def show(self):
    return f"{self._name}"

c1=Car("Adarsh")
print(c1.__doc__)
print(c1._name)


#private access ke liye __double underscore use kro

class Car:
  '''For Private Access'''
  def __init__(self,name,marks):
    self.__name=name
    self.__marks=marks

  def show(self):
    return f"{self.__name,self.__marks}"


c1=Car("Adarsh",89)
# print(c1.__name)
print(c1.__doc__)
print(c1.show())


#Access Private with Mangling name

class Car:
  '''For Private Access using Mangling name which prints name and marks'''
  def __init__(self,name,marks):
    self.__name=name
    self.__marks=marks

  def show(self):
    return f"{self.__name,self.__marks}"


c1=Car("Adarsh",89)
# print(c1.__name)
print(c1.__doc__)
print(c1._Car__name)
print(c1._Car__marks)


#getter and Setter

#without getter setter
#this code give us error for 
# class Car:
#   def __init__(self,name,marks):
#     self.__name=name
#     self.__marks=marks

#   s1=Car("Ram",78)
#   print(s1.name)


#using Getter and setter also there are 2 methods of using getter and setter 
#its No 1 method

class Student:
  '''For Getter And Setter outputs it will prints'''
  def __init__(self,name,marks):
    self.__name=name
    self.__marks=marks

#getter reads the variable into private/protected we used
  def get_marks(self):
    return self.__marks
  
#setter used for set the value into variable

  def set_marks(self,value):
    if 0<= value<=100:
      self.__marks=value
    else:
      print("Invalid marks! (0-100 allowed only)")
s1=Student("Aditi",58)
print(s1.__doc__)
print(s1.get_marks()) #it read value now it calls getter method
s1.set_marks(99) # it sets the new value into marks using setter 
print(s1.get_marks()) # now it will prints the updated value 99
s1.set_marks(105)
print(s1.get_marks()) #firstly it prints error then it show us previous value




# now using different approach for getter and setter its called Pythonic way (@property Decorater)

class Student:
  '''For Getter And Setter Pythonic Way @property Decorater outputs it will prints'''
  def __init__(self,name,marks):
    self.__name=name
    self.__marks=marks

#getter reads the variable into private/protected we used
  @property #its for getter purpose
  def marks(self):
    return self.__marks
  
#setter used for set the value into variable
  @marks.setter #setter style 
  def marks(self,value):
    if 0<= value<=100:
      self.__marks=value
    else:
      print("Invalid marks! (0-100 allowed only)")
s1=Student("Aditi",58)
print(s1.__doc__)
print(s1.marks) #it read value now it calls getter method
s1.marks=99 # it sets the new value into marks using setter 
print(s1.marks) # now it will prints the updated value 99
s1.marks=105
print(s1.marks) #firstly it prints error then it show us previous value



