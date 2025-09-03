# n=int(input())
# for i in range(1,n+1):

# import time
# print("Loading",end=" ", flush=True)
# time.sleep(5)
# print("...done")

#its print late but both at end
# import time
# print("Loading",end=" ", flush=False)
# time.sleep(5)
# print("...done")

#stdout its print output in terminal or console same as print is doing
import sys
# print("Hello world",file=sys.stdout)


# with open("output.txt","w") as f:
#   print("this will go into this output file",file=f)
#   print("so this line will also go there.",file=f)

# print("this will show into this console.")


# import sys
# print("Hello, world", file=sys.stdout)
# print("This is error", file=sys.stderr)


def log_message(msg, file=sys.stdout):
    print(f"[LOG] {msg}", file=file)
    print(f"[INFO] {msg}", file=file)

with open("log.txt", "w") as f:
    log_message("Saving to file", file=f)
    log_message("He is devil himself", file=f)

log_message("Printing to console")
