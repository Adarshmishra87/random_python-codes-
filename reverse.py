# n=int(input())
# for i in range(10,0,-1):
#   print(f"{n}X{i}={n*(i)}")  



#function & recursion


# def avg():
#   a=int(input("enter your number"))
#   b=int(input("enter your number"))
#   c=int(input("enter your number"))

#   avg=((a+b+c)/3)
#   print(avg)

# avg()

# import builtins
# print(dir(builtins))


# def add(a,b):
#   '''This is starting of function styling'''
#   return a+b

# print(add(5,6))
# print(add.__doc__)

def shout(name):
  return name.upper()
def whisper(name):
  return name.lower()
def hear(style,message):
  return style(message)


print(hear(whisper,"ADARSH"))

'''Recurison hmm'''
def fact(n):
  if n==0:
    return 1
  return n*fact(n-1)

print(fact(5))


'''nested function style'''
def outer():
  def inner():
    print("Inner print horhaa hai ab")
  inner()

outer()



