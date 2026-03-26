arr = [int(i) for i in input().split()]
ctn = 0

for i in range(len(arr)):
    if i == 0:
        mx = arr[i]
    if i > 0:
        if arr[i - 1] < arr[i]:
            ctn += 1

print(ctn)