n = int(input())
arr = []

for i in range(n):
    row = []
    for j in input().split():
        row.append(int(j))
    arr.append(row)

res = []

for i in range(n):
    arr[i][i], arr[i][n - 1 - i] = arr[i][n - 1 - i], arr[i][i]


for i in range(n):
    for j in range(n):
        print(arr[i][j], end=' ')
    print()
            