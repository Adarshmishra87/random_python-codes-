n=int(input("Enter your number of pattern U wanted to Print\n"))
# for i in range(1,n+1):
#   stars=2*i-1
#   print("*" *stars)


for i in range(1,n+1):
  print(" "*(n-i),end=" ")
  print("*"*(2*i-1),end=" ")
  print(" ")



# for i in range(1,n+1):
#   print("*"*i,end=" ")
#   print(" ")

# for i in range(n):
#     for j in range(5):  # Fixed width for 'A'
#         if ((j == 0 or j == 4) and i != 0) or \
#            ((i == 0 or i == 3) and (j > 0 and j < 4)):
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

for i in range(n):
  for j in range(n):
    if (i in (0,2)and j in (0,1,2)) or(i==1 and j in (0,2))or(i in (3,4)and j==1)  or (i==5 and j in (0,1,2)):
      print("*",end=" ")
    else:
      print(" ",end=" ")
  print()

for i in range(n):#row its
  for j in range(n):
    if i==0 or i==n-1 or j==0 or j==n-1:
      print("*",end=" ")
    else:
      print(" ",end=" ")
  print("\n")
      
for i in range(n):
  for j in range(n):
    if (i in (0,2)and j in (0,1,2)) or(i==1 and j in (0,2))or(i in (3,4)and j==1)  or (i==5 and j in (0,1,2)):
      print("*",end=" ")
    else:
      print(" ",end=" ")
  print()


for i in range(n):
  for j in range(n-1):
    if i==0 or i==3:
      print("*",end=" ")
    elif j==1 and j==9 or i in (1,2,3,4,5,6):
      print("*",end=" ")
    else:
      print(" ",end=" ")
  print()