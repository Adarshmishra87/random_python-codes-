import random

guess=1
n=random.randint(1,100)
a=-1
while(a!=n):
  a=int(input("Enter your lucky number "))
  if a>n:
    print("Lower number please")
  elif a<n:
    print("Higher number please")

  guess+=1
  
print(f"You have guess the number {n} correctly in {guess} attempts.")