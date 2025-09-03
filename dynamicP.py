memo={}

def fact(n):
  if n in memo:
    return memo[n]
  if n<=1:
    memo[n]=1
    return memo[n]
  memo[n]=n*fact(n-1)
  print(fact(5))
  return memo[n]

print(fact(5))