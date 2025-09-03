with open("poem.txt") as T:
  if "always" in T.read() :
    print("Yes it's contained")
  else:
    print(T.readline())