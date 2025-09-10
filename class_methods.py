class Employee:
  a=2
#with out using class method
  def show(self):
    print(f"Without using class method its value is: {self.a}")

ax=Employee()
ax.a=45
ax.show()

class Employee:
  a=2
  #with using class method 
  @classmethod
  def show(self):
    print(f"class Method when using its value is: {self.a}")

ax=Employee()
ax.a=45
ax.show()