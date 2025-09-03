with open("textss.txt") as f:
  lines=f.readlines()

lineno=1
for line in lines:
  if ("python" in line):
    print(f"Yes it is present into this line number at: {lineno}")
    break
  lineno+=1

else:
 print("Its not presented there")  
