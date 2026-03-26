arr = [int(i) for i in input().split()]
temp = arr.pop(-1)
res = []
res.append(temp)
res.extend(arr)
print(*res)

