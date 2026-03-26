import math

n = int(input())
res = []
m = 0
for i in range(n + 1):
    res.append(math.factorial(n) // (math.factorial(m) * math.factorial(n - m)))
    m += 1

#print(math.factorial(n) / (math.factorial(m) * math.factorial(n - m)))
print(res)