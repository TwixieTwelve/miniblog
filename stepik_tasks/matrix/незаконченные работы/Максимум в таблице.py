n = int(input())
m = int(input())
res = []
mx = -100
mx_i = 0
mx_j = 0


for i in range(n):
    row = []
    for j in input().split():
        #s = input().split()
        row.append(int(j))
    res.append(row)


for i in range(n):
    for j in range(m):
        print('res[i][j]', res[i][j])
        if int(res[i][j]) > mx:
            print('mx', mx)
            mx = int(res[i][j])
            mx_i = i
            mx_j = j


                


print(mx_i, mx_j)