arr = [i for i in input().split()]
res = []
in_res = []

i = 0
while i < (len(arr)):
    #if i == 0:
    in_res.append(arr[i])
    if i != len(arr) - 1:
        if arr[i] != arr[i + 1]:
            #in_res.pop(-1)
            res.append(in_res)
            in_res = []
    
    else:
        res.append(in_res)
        in_res = []
    i += 1


print(res)