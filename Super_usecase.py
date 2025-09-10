class Home:
  def __init__(self,name):
    self.name=name

  def door2(self):
    return f"Your House name is {self.name}"
  
class child(Home):
  def __init__(self,name,house_no):
    super().__init__(name)
    self.house_no=house_no


  def door2(self):
    return f"Your House name is {self.name} and house number will be {self.house_no}"
  

c1=child("Takashi","45")
print(c1.door2())
d1=c1.door2()
print(d1.upper())

