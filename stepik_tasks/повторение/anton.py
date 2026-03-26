anton = ['a', 'n', 't', 'o', 'n']
ctn = 0
res = []


for i in range(int(input())):
    n = (input())

    for j in n:
        if j == anton[ctn]:
            if ctn != 4:
                ctn += 1
            #print('zhash')
        
            
    if ctn == 4:
        res.append(i + 1)
    ctn = 0

print(*res)