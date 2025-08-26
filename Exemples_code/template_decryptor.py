s = input()
un = ''
i = 0
while i < len(s):
    if s[i] == '[':
        for j in range(4):
            un += s[i + 3 + j]
                    
        print(chr(int(un)), end='')
        i += 7
        un = ''
    else:
        print(s[i], end='')
    i += 1

#input data: "Hello, my name is [u-1061][u-1072][u-1082][u-1080]!"