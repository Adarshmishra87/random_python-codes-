n=int(input())

# for i in range(n):
#     for j in range(5):  # Fixed width for 'A'
#         if ((j == 0 or j == 4) and i != 0) or \
#            ((i == 0 or i == 3) and (j > 0 and j < 4)):
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

def pattern(n):
  for i in range(n):
    for j in range(n):
      if (i in (0,2)and j in (0,1,2)) or(i==1 and j in (0,2))or(i in (3,4)and j==1)  or (i==5 and j in (0,1,2)):
        print("*",end=" ")
      else:
        print(" ",end=" ")
    print()

  return i

pattern(n)