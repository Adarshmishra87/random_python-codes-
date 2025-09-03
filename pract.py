d={}
n=int(input())
for i in range(n):
  key=input("Enter key here\n")
  
  value=input("Enter value here\n")
  d.update({key:value})
print(d)

