n = int(input())
res = []
flag = False
for i in range(n):
    row = []
    for j in input().split():
        row.append(int(j))
    res.append(row)

#print(res)
temp_row1 = []
temp_row2 = []

for i in range(n):
    for j in range(n):
        if ((i > j) and (i < n - 1 - j)) or ((i > j) and (i > n - 1 - j)) or (((i + j + 1) == n) and i > j) and i != j:
            temp_row1.append(res[i][j])
            i, j = j, i
            temp_row2.append(res[i][j])
            i, j = j, i

'''for i in range(n):
    for j in range(n):
        if ((i < j) and (i < n - 1 - j)) or ((i < j) and (i > n - 1 - j)) or (((i + j + 1) == n) and i < j) and i != j:
            temp_row2.append(res[i][j])'''



            

if temp_row1 == temp_row2:
    print('YES')
else:
    print('NO')
print(temp_row1)
print(temp_row2)


'''for i in range(n):
    for j in range(n):
        if ((i > j) and (i < n - 1 - j)) or ((i > j) and (i > n - 1 - j)):
            temp1 = res[i][j]
            print('temp1 =', temp1)
        if ((i < j) and (i > n - 1 - j)) or ((i < j) and (i < n - 1 - j)):
            temp2 = res[i][j]
            print('temp2 =', temp2)
        if temp1 != temp2:
            flag = True
if flag:
    print('no')
else:
    print('yes')
            '''