n = int(input())
mtx = []
mx = -100

for i in range(n):
    row = []
    for j in input().split():
        row.append(int(j))
    mtx.append(row)

for i in range(len(mtx)):
    for j in range(len(mtx)):

        if ((i > j) and (i < n - 1 - j)) or ((i < j) and (i > n - 1 - j)) or (i == j) or ((i + j + 1) == n):
            print('(mtx[i][j]) =', (mtx[i][j]))
            if (mtx[i][j]) > mx:
                mx = (mtx[i][j])

print(mx)