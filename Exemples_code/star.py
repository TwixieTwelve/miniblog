num = int(input())
flag = False
n1 = num //  2
n2 = num % 2

for i in range(0, num - n1):
    for j in range(i + n2):
        if i > -1:
            flag = True
            
        print('*', end='')
    print()        


if flag == True:
    for i in range(num - n1, 0, -1):
        for j in range(i - 1):
            print('*', end='')
        print()