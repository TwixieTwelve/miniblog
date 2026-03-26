n = int(input())
arr = []

for i in range(n):
    row = []
    for j in input().split():
        row.append(int(j))
    arr.append(row)

print(arr)

print()
for i in range(n):
    for j in range(n):
        print(arr[j][i], end=' ')
    print()

print()




