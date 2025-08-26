flag_shipr = False
flag_deshipr = False

flag_ans = input('You want encrypt or decrypt (e / d)?: ')

if flag_ans == 'e':
    flag_shipr = True
else:
    flag_deshipr = True

if flag_shipr:
    s = input('write what needs to be encrypted: ')
    rot = int(input('write the encryption STEP: '))
    res = ''

    for i in range(len(s)):
        if s[i] not in (' !#$%&*+-=?@^_"'):
            res += chr(ord(s[i]) + rot)
        else:
            res += s[i]

            

if flag_deshipr:
    lang = input('language (ru / en)')
    s = input('write what needs to be decrypted: ')
    rot = int(input('write the decryption STEP: '))
    direc = (input('direction? (l / r): '))
    res = ''

    if lang == 'en':
        if direc == 'l':
            for i in range(len(s)):
                if s[i] not in (' !#$%&*+-=?@^_"'):
                    if s[i] == 'A':
                        res += chr(ord('Z') - rot)
                    elif s[i] == 'a':
                        res += chr(ord('z') - rot)
                    else:
                        res += chr(ord(s[i]) - rot)
                else:
                    res += s[i]



        if direc == 'r':
            for i in range(len(s)):
                if s[i] not in (' !#$%&*+-=?@^_"'):
                    if s[i] == 'Z':
                        res += chr(ord('A') + rot)
                    elif s[i] == 'z':
                        res += chr(ord('a') + rot)
                    else:
                        res += chr(ord(s[i]) + rot)
                else:
                    res += s[i]





    if lang == 'ru':
        if direc == 'l':
            for i in range(len(s)):
                if s[i] not in (' !#$%&*+-=?@^_"'):
                    if s[i] == 'А':
                        res += chr(ord('Я') - rot)
                    elif s[i] == 'а':
                        res += chr(ord('я') - rot)
                    else:
                        res += chr(ord(s[i]) - rot)
                else:
                    res += s[i]



        if direc == 'r':
            for i in range(len(s)):
                if s[i] not in (' !#$%&*+-=?@^_"'):
                    if s[i] == 'Я':
                        res += chr(ord('А') + rot)
                    elif s[i] == 'я':
                        res += chr(ord('а') + rot)
                    else:
                        res += chr(ord(s[i]) + rot)
                else:
                    res += s[i]


print(res)