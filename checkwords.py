with open("textss.txt") as f:
  content=f.read()

if ("python" in content):
  print("Yes it is present")
else:
  print("Its not presented there")