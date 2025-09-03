message="Donkey is here just catch the donkey\n".lower()
with open("new_file.txt","w") as f:
  f.write(message)

with open("new_file.txt","r") as f:
  content=f.read()

  content+=content.replace("Donkey".lower(),"#######")


with open("new_file.txt","w") as f:
  f.write(content)

      