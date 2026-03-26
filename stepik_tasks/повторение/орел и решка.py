s = input()
ctn = 0
mx = 0
flag_ne_nasel_o = True

for i in s:
    if i == 'О':
        flag_ne_nasel_o = False
        ctn = 0
    
    if i == 'Р':
        flag_ne_nasel_o = True
        if flag_ne_nasel_o:
            ctn += 1

    if ctn > mx:
        mx = ctn

print(mx)