arr = [int(i) for i in input().split()]
res = []
ctn = 0
res1 = 0
flag = False

if len (arr) % 2 != 0:
    flag = True

i = 0
while i < (len(arr)):
    res1 += arr[i]
    ctn += 1
    if ctn == 2:
        res.append(arr[i])
        res.append(res1 - arr[i])
        ctn = 0
        res1 = 0
    i += 1

if flag:
    res.append(arr[-1])
print(res)


