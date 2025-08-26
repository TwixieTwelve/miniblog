import random

def passwd_gen(leng, s):
    return ''.join(random.choice(s) for _ in range(leng))

digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = '!#$%&*+-=?@^_'
chars = digits + lowercase_letters + punctuation + uppercase_letters

cnt = int(input('Сколько паролей ты хочешь сгенерировать?'))
lngt = int(input('Сколько символов должен содержать пароль?'))

for i in range(cnt):
    print(passwd_gen(lngt, chars))