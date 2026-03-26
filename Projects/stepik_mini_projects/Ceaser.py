
def encoding(s, foot, leng):
    res = ''    
    if leng == 'ru':
        foot %= 32   # алфавит из 32 букв
        for i in range(len(s)):
            if s[i].isalpha():
                if s[i].isupper() and (ord(s[i]) + foot) > ord('Я'):
                    res += chr(ord('А') + ((ord(s[i]) + foot) - ord('Я')) - 1)
                elif s[i].islower() and (ord(s[i]) + foot) > ord('я'):
                    res += chr(ord('а') + ((ord(s[i]) + foot) - ord('я')) - 1)
                else:
                    res += chr(ord(s[i]) + foot)
            else:
                res += s[i]

    if leng == 'en':
        foot %= 26   # алфавит из 26 букв
        for i in range(len(s)):
            if s[i].isalpha():
                if s[i].isupper() and (ord(s[i]) + foot) > ord('Z'):
                    res += chr(ord('A') + ((ord(s[i]) + foot) - ord('Z')) - 1)
                elif s[i].islower() and (ord(s[i]) + foot) > ord('z'):
                    res += chr(ord('a') + ((ord(s[i]) + foot) - ord('z')) - 1)
                else:
                    res += chr(ord(s[i]) + foot)
            else:
                res += s[i]

    return res






def decoding(s, foot, leng):
    res = ''    
    if leng == 'ru':
        foot %= 32   # алфавит из 32 букв
        for i in range(len(s)):
            if s[i].isalpha():
                if s[i].isupper():
                    code = ord(s[i]) - foot
                    if code < ord('А'):
                        code = ord('Я') - (ord('А') - code - 1)
                    res += chr(code)

                elif s[i].islower():
                    code = ord(s[i]) - foot
                    if code < ord('а'):
                        code = ord('я') - (ord('а') - code - 1)
                    res += chr(code)
            else:
                res += s[i]


    if leng == 'en':
        foot %= 26   # алфавит из 32 букв
        for i in range(len(s)):
            if s[i].isalpha():
                if s[i].isupper():
                    code = ord(s[i]) - foot
                    if code < ord('A'):
                        code = ord('Z') - (ord('A') - code - 1)
                    res += chr(code)

                elif s[i].islower():
                    code = ord(s[i]) - foot
                    if code < ord('a'):
                        code = ord('z') - (ord('a') - code - 1)
                    res += chr(code)
            else:
                res += s[i]

    return res





enc_dec = input("Кодировка / Расшифровка: (c / e) ")
leng = input('Язык: (ru / en) ')
s = input("Строка: ")
foot = int(input("Сдвиг: "))
res = ''

if enc_dec == 'c':
    print(encoding(s, foot, leng))

if enc_dec == 'e':
    print(decoding(s, foot, leng))
