def loop_args(*names):
  for students in names:
    print("hello "+ students)

loop_args("Aaash","Rahul","Saerchil","Kveash")

def total_sum(*allsum):
    return sum(allsum)


total_sum(1,2,3,4,5)
