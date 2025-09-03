words=["Donkey","Bad","There","Side"]

with open("news_file.txt", "r", encoding="utf-8") as f:
    content=f.read()

for word in words:
    content=content.replace(word,"#"* len(word))


with open("news_file.txt","w", encoding="utf-8") as f:
    f.write(content)
      