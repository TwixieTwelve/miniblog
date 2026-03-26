n = int(input())
m = int(input())
res = []
arr = []

mx = 0
mx_i = 0
mx_j = 0


for i in range(n):
    row = []
    for j in input().split():
        row.append(int(j))
    res.append(row)


change_j_1 = int(input())
change_j_2 = int(input())

for i in range(n):
    res[i][change_j_1], res[i][change_j_2] = res[i][change_j_2], res[i][change_j_1]

for i in range(n):
    for j in range(m):
        print(res[i][j], end=' ')
    print()