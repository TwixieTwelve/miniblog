n = int(input('n '))

i1 = 0
ii = 0
iii = 0
iv = 0
ctn = 0

for i in range(n):
    x = int(input('x '))
    y = int(input('y '))

    if (x > 0 and y > 0) and (x != 0 and y != 0):
        i1 += 1
        #print('i', i, x, y)
    elif (x < 0 and y > 0) and (x != 0 and y != 0):
        ii += 1
    elif (x < 0 and y < 0) and (x != 0 and y != 0):
        iii += 1
        #print('i', i, x, y)
    elif (x > 0 and y < 0) and (x != 0 and y != 0):
        iv += 1
    
print('Первая четверть:', i1)
print('Вторая четверть:', ii)
print('Третья четверть:', iii)
print('Четвертая четверть:', iv)

