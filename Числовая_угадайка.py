import random                    # подключаем модуль

def is_valid(num1):
    if 1 <= num1 <= 100:
        return True
    else:
        return False



num1 = random.randint(1, 101)

print('Добро пожаловать в числовую угадайку')

win_flag = False

while not win_flag:
    user_num = input('Введите число: ')
    if is_valid(int(user_num)):
        user_num = int(user_num)

        if user_num < num1:
            print('Ваше число меньше загаданного, попробуйте еще разок')
        elif user_num > num1:
            print('Ваше число больше загаданного, попробуйте еще разок')
        elif user_num == num1:
            print('Вы угадали, поздравляем!')
            win_flag = True
    else:
        print('А может быть все-таки введем целое число от 1 до 100?')


print('Спасибо, что играли в числовую угадайку. Еще увидимся...')