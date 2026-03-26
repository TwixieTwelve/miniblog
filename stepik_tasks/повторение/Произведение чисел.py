arr = []
flag = False

for i in range(int(input('n '))):
    arr.append(int(input('num ')))

res = int(input('res '))

for i in arr:
    for j in arr:
        if i * j == res:
            print('ДА')
            flag = False
            break
        if i * j != res:
            flag = True

if flag:
    print('НЕТ')