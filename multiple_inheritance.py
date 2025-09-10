class Father:
  def skills(self):
    print("Father:Drive")

class Mother:
  def skills(self):
    print("Mother:Singing,Dancing")

class child(Father,Mother): #multiple inheritance
  def skills(self):
    print("I am child")
    Father.skills(self) #call specific parent methods 
    Mother.skills(self)


c=child()
c.skills()

#first call the child class then call the parent methods
  
#Main Problems real case Diamond Problem urf MRO(Method Resolution Order)

class A:
  def show(self):
    print("A")
  
class B:
  def show(self):
    print("B")

class C:
  def show(self):
    print("C")

class D(B,C):
  pass

d=D()

d.show() #it show B class becaue firstly it goes from D to B then To C then A and then Object
#as show into here: 
#[<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class 'object'>]

print(D.mro())



#real problem

class Engine:
  def start(self):
    print("Start the engine")

class Music:
  def play(self):
    print("Play music")

class Car(Engine,Music):
  pass

c=Car()
c.play()
c.start()