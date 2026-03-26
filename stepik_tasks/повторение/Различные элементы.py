arr = [int(i) for i in input().split()]
temp = 0
ctn = 0
for i in arr:
    if i != temp:
        ctn += 1
        temp = i

print(ctn)