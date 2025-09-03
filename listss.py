# # # # # friends=["apple","rahul",54,True,36.0]

# # # # # print(friends.append(5245))



# # # # # #unpacking operator
# # # # # a,b,*rest=[1,2,3,4,5]
# # # # # print(a,b)
# # # # # print(rest)

# # # # #list slicing advancing
# # # # a=[1,2,14,50,7,6,0,10,3,4,5]
# # # # # print(a[1:5:2])
# # # # print(a.sort())
# # # # print(a)
# # # # print(a[::-1])

# # # #using enumerates()
# # # for i, value in enumerate(['a','b','c']):
# # #   print(i,value)
  
# # a=int(input())
# # for i,ch in enumerate(a):
# #   if i%2==0:
# #     print(i,ch)

# # from collections import deque
# # d=deque([1,2,3])
# # d.appendleft(0)
# # d.pop()
# # print(d)

from collections import Counter
c=Counter("Hi I am Adarsh Mishra")
print(c)
print(c.most_common(1))



# import collections
# print(dir(collections))


#rotate style

from collections import deque
d=deque([22,100,558,147])
d.rotate(5)

print(d)
d=deque(sorted(d))
print(d)

#ChainMap()

from collections import ChainMap

default={'color':'red','user':'guest'}
cmd={'color':'black'}
env={'user':'admin'}
combined=ChainMap(default,env,cmd)
print(combined['color'])
print(combined['user'])


# sort
# from collections import deque
# a.sort()
# print(a)
# a=[1,5,8,0,12,3,96,4,78]
# del a[1:5]
# a.remove(96)
# print(a)
