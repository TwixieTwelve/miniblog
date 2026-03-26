n = int(input())
m = int(input())
res = []
for i in range(n):
    row = []
    for j in range(m):
        row.append(i * j)
    res.append(row)

for i in range(n):
    for j in range(m):
        print(res[i][j], end=' ')
    print()

#rjast() ljust()