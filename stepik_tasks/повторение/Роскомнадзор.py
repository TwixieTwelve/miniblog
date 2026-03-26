wrd = [i for i in input()]
#wrd = input()
a = ord('а') - 1 #1072
ctn = 0

zap = [' ', 'з', 'а', 'п', 'р', 'е', 'т', 'и', 'л', ' ', 'б', 'у', 'к', 'в', 'у']
wrd.extend(zap)

while len(wrd) != 0:
    a += 1 #a
    print(''.join(wrd), chr(a))
    ctn = wrd.count(chr(a))
    i = 0
    #print('letter', chr(a))
    #print('ctn', ctn)
    while i != ctn:
        for j in wrd:
            if j == ' ':
                continue
            elif j == chr(a):
                wrd.remove(chr(a))
                i += 1

        #print(i)

    
    
print(wrd)