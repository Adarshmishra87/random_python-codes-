# def great(a,b,c):
#     if a>=b and a>=c:
#       print("a is greater",a)
#     elif b>=a and b>=a:
#       print("b is greater",b)
#     else:
#        print("c is big",c)

# great(5,3,6)

# n=int(input())
# def recursion_numbers(n):
#   if n==0:
#     return 0
#   return recursion_numbers(n-1)+n

# print(recursion_numbers(n))
# def sum_all(n):
#   if n==1:
#     return 1
#   return sum_all(n-1)+n

# print(sum_all(n))



# def facto_ji(n):
#   if n==0 or n==1:
#     return 0
#   return facto_ji(n-1)*n

# print(facto_ji(n))


# def facto_ji(n):
#   if n==0:
#     return 0
#   elif n==1:
#     return 1
  
#   return facto_ji(n-1)+facto_ji(n-2)

# print(facto_ji(n))


# def pattern(n):
#   if n==0:
#     return
#   print("*"*n)
#   pattern(n-1)

# pattern(n)




# def inches_cm(n):
#   return n*2.54

# print(inches_cm(n))



# def strip_use(l,word):
#   empty=[]
#   for i in l:
#     if not (i==word):
#       empty.append(i.strip(word))
#   return empty

# l=["Adarsh","king","badasha","supervillian"]

# print(strip_use(l,"an"))
# print(strip_use(l,"ilshger"))
# print(strip_use(l,"asha"))





# def vowels(l,word):
#   n=[]
#   for i in l:
#     if not (i==word):
#       n.append(i.strip(word))
#   return n
# l=["there is a home","You stay there for fun","always be there for me"]
# print(vowels(l,"aeiou"))


n=int(input())
def mul(n):
  for i in range(1,11):
    print(f"{n}X{i}={n*i}")

mul(n)