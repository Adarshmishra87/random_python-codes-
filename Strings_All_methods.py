# # # # # # # # # # # # # # # a="Hello World"
# # # # # # # # # # # # # # # print("Strings All Methods Style")

# # # # # # # # # # # # # # # print("String Basics\n")
# # # # # # # # # # # # # # # print(type(a))
# # # # # # # # # # # # # # # print(len(a))
# # # # # # # # # # # # # # # print(a[0])
# # # # # # # # # # # # # # # print(a[-1])
# # # # # # # # # # # # # # # print(a[0:5])
# # # # # # # # # # # # # # # print(a[:])
# # # # # # # # # # # # # # # print(a[::-1])

# # # # # # # # # # # # # # # print("String Methods (Common):\n")

# # # # # # # # # # # # # # # s="python is mine"
# # # # # # # # # # # # # # # print(s.capitalize())
# # # # # # # # # # # # # # # print(s.lower())
# # # # # # # # # # # # # # # print(s.upper())
# # # # # # # # # # # # # # # print(s.title())
# # # # # # # # # # # # # # # print(s.swapcase())
# # # # # # # # # # # # # # # print(s.strip())
# # # # # # # # # # # # # # # print(s.lstrip())
# # # # # # # # # # # # # # # print(s.rstrip())

# # # # # # # # # # # # # # # print("Search & Count:\n")
# # # # # # # # # # # # # # # s="Hello World"
# # # # # # # # # # # # # # # print(s.count("l"))
# # # # # # # # # # # # # # # print(s.find("e"))
# # # # # # # # # # # # # # # print(s.startswith("Hello"))
# # # # # # # # # # # # # # # print(s.endswith("ld"))
# # # # # # # # # # # # # # # print(s.index("H"))
# # # # # # # # # # # # # # # print("world" in s)
# # # # # # # # # # # # # # # print("world" not in s)


# # # # # # # # # # # # # # # print("Replace & Modify\n")
# # # # # # # # # # # # # # # g="Jai Hind"
# # # # # # # # # # # # # # # print(g.replace("Jai","Bharat"))

# # # # # # # # # # # # # # # print("String Formatting\n")
# # # # # # # # # # # # # # # name="Adarsh"
# # # # # # # # # # # # # # # age=22
# # # # # # # # # # # # # # # print(f"Hi I am {name} and age is {age} ")
# # # # # # # # # # # # # # # print("Hi I am {} and age is {}".format(name,age))
# # # # # # # # # # # # # # # print("Hi I am %s, age is %d" % (name,age))

# # # # # # # # # # # # # # # print("Splitting & Joining\n")

# # # # # # # # # # # # # # # sp="apple,banana,cherry"
# # # # # # # # # # # # # # # print(sp.split(","))
# # # # # # # # # # # # # # # print("".join(["Hello","World"]))

# # # # # # # # # # # # # # print("Checking Characters\n")
# # # # # # # # # # # # # # s="python123"
# # # # # # # # # # # # # # print(s.isalnum())
# # # # # # # # # # # # # # print("Adarsh".isalpha())
# # # # # # # # # # # # # # print(s.isdigit())
# # # # # # # # # # # # # # print(s.isascii())
# # # # # # # # # # # # # # print("123".isdigit())
# # # # # # # # # # # # # # print(s.isalnum())
# # # # # # # # # # # # # # print(" ".isspace())
# # # # # # # # # # # # # # print("python\n".islower())

# # # # # # # # # # # # # # print("Checking Characters\n")
# # # # # # # # # # # # # # b="hello"
# # # # # # # # # # # # # # print(b.center(10,"-"))
# # # # # # # # # # # # # # print(b.ljust(10,"*"))
# # # # # # # # # # # # # # print(b.rjust(10,"+"))
# # # # # # # # # # # # # # print("42".zfill(5))



# # # # # # # # # # # # # print("Encoding & Decoding")
# # # # # # # # # # # # # s="hello"
# # # # # # # # # # # # # print(s)
# # # # # # # # # # # # # en=s.encode("utf-8")
# # # # # # # # # # # # # print(en)
# # # # # # # # # # # # # print(en.decode("utf-8"))


# # # # # # # # # # # # print("Translate & Maketrans")
# # # # # # # # # # # # # tab=str.maketrans("abcd","8965")
# # # # # # # # # # # # # print(s)
# # # # # # # # # # # # # print(s.translate(tab))
# # # # # # # # # # # # translate_single_Version=str.maketrans({"a":"A","b":"F","c":"U","d":"C"})
# # # # # # # # # # # # print(s.translate(translate_single_Version))
# # # # # # # # # # # s="the weater is beautiful world for You AEMEN IN OTHERS FORYOU"
# # # # # # # # # # # # tab=str.maketrans("","","aeiouAEIOU")
# # # # # # # # # # # tab=str.maketrans("aeiouAEIOU","**********")
# # # # # # # # # # # print(s.translate(tab))



# # # # # # # # # # print("String Multiplication")
# # # # # # # # # # s="A"
# # # # # # # # # # print(s*101)

# # # # # # # # # print("String Multiplication")
# # # # # # # # # s="python"

# # # # # # # # # for ch in s:
# # # # # # # # #   print(ch)
# # # # # # # # # #print looping here
# # # # # # # # # rev="".join([s[i] for i in range(len(s)-1,-1,-1)])
# # # # # # # # # print(rev)


# # # # # # # # # print("Advanced String Tricks")
# # # # # # # # # s="me love Python"
# # # # # # # # s="121"
# # # # # # # # # print(" ".join(s.split()[::-1]))


# # # # # # # # #palindrome no
# # # # # # # # print(s==s[::-1])

# # # # # # # s="beautiful"
# # # # # # # print("['" + "', '".join(s) + "']")
# # # # # # # print("".join(ch for ch in s if ch.lower() not in "aeiou"))

# # # # # # print("Regex with Strings")
# # # # # # import re
# # # # # # s="email is jimmy@gmail.com"
# # # # # # email=re.findall(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9._]+\.[A-Z|a-z]{2,}\b",s)
# # # # # # print(email)

# # # # # print(r"Raw Strings\n")

# # # # # print("Bytes & Strings")
# # # # # b=b"python"
# # # # # print(b.decode())
# # # # # s="python"
# # # # # print(s.encode())

# # # # print("f-string Advanced")
# # # # x,y=5,10
# # # # print(f"{x}+{y}={x+y}")
# # # # print(f"{3.14159:.2f}")

# # # print("String Benchmarks")
# # # words=["python","is","cool"]
# # # print(" ".join(words))

# # print("Unicode / Emojis")
# # s="I ❤️ Python"

# # print(s.encode("utf-8"))

# print("Ultra-Advanced (AST + Template Strings)")
# from string  import Template
# t=Template("Hello $name, welcome to $place")
# print(t.substitute(name="Adarsh",place="Uttar Pradesh"))


d=['darsad','asda','asda','dae@#@#$#$','dsfsf']
d.sort(key=len)

print(d)


