n = int(input())
arr = []

for i in range(n):
    row = []
    for j in input().split():
        row.append(int(j))
    arr.append(row)

res = []

for i in range(n // 2):
    arr[i], arr[n - 1 - i] = arr[n - 1 - i], arr[i]



for i in range(n):
    for j in range(n):
        print(arr[i][j], end=' ')
    print()
            