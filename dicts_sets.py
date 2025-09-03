d={
  "character":"abc",
  "name":"Adarsh",
  "age":52
}

print(d.items())
print(d.keys())
print(d.values())
print(d.update({"car":"bmw"}))
print(d.get("name"))
print(d)

print(d,type(d))
# d["car"]="bmw"
# print(d)

# d.pop("name")
# print(d)

# del d["car"]
# print(d)
# d.clear()
# print(d)


s1={1,2,3,4,5,6,2,1,0}
# print(s1, 's1 value using curly braces {} sets')
s2=set([1,2,3,4,5,6,2,1,0])
# print(s2 , 'after set() construtor appled')

s3={1,5,6,8,55,798}
# print(s1.union(s3))
# print(s1.intersection(s3))
# s1.pop()
# print(s1)
# s1.pop()
# print(s1)


s1.clear()
print(s1)#set is clear shows set()
print(s1.union(s2))
print(s1.isdisjoint(s2))
print(s1.issubset(s2))
print(s1.issuperset(s2))#False
print(s1.symmetric_difference(s3))
print(s1.symmetric_difference_update(s2))

print(d.get("name1","not found any key"))
# print(d["name"]) #error dega kyu ki ye safe method nhi hai for accessing key directly that's why.
s1-s2
print(s1)
