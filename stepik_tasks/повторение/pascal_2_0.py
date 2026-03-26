import math

n = int(input())
res = []
m = 0

for j in range(n):
    for i in range(j + 1):
        res.append(math.factorial(j) // (math.factorial(m) * math.factorial(j - m)))
        m += 1
    print(*res)
    res = []
    m = 0

print(*res)