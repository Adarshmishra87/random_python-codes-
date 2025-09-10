with open("this.txt") as f:
  content=f.read()


with open("this_copy.txt") as f:
  content2=f.read()

if content in content2:
  print("Yes it is present")
else:
  print("No ")

