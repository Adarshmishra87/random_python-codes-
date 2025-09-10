#operator overloading
class Sum:
  def __init__(self,n):
    self.n=n

  def __add__(self,num):
    return self.n + num.n
  
  def __sub__(self,num):
    return self.n - num.n

  def __truediv__(self,num):
    return self.n / num.n
  def __floordiv__(self,num):
    return self.n // num.n



n=Sum(1)
m=Sum(2)

print(n+m)
print(n-m)
print(n/m)
print(n//m)



