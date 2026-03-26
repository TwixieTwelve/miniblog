n = int(input())
arr = []

for i in range(n):
    row = []
    for j in input().split():
        row.append(int(j))
    arr.append(row)

v1, l2, p3, n4 = 0, 0, 0, 0

for i in range(n):
    for j in range(n):
        if (i != j) and (j != n - 1 - i):
            if i > j:
                if i < n - 1 - j:
                    l2 += arr[i][j]
                if i > n - 1 - j:
                    n4 += arr[i][j]
            if i < j:
                if i < n - 1 - j:
                    v1 += arr[i][j]
                if i > n - 1 - j:
                    p4 += arr[i][j]


print('Верхняя четверть:', v1)
print('Правая четверть:', p3)
print('Нижняя четверть:', n4)
print('Левая четверть:', l2)

