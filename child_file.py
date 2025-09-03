#two ways to write it 

# with open("Child.txt", "w") as f:
#     for n in range(2, 21):
#         f.write(f"Table of {n}:\n" + "\n".join(f"{n} x {i} = {n*i}" for i in range(1, 11)) + "\n\n")






def multiple(n):
    table= ""
    for i in range(1,11):
        table+=f"{n}x{i}={n*i}\n"

    with open(f"tables/tables_{n}.txt","w")as f:
        f.write(table)


for i in range(1,21):
    multiple(i)


