import time



time_flag = False  
rounds = int(input('Сколько у вас раундов?: '))
if rounds > 1:
    time_of_round = int(input('Укажите время перерыва между раундами?: '))
else:
    time_flag = True 

n = int(input('Сколько у вас упражений?: '))
exercise = []
for i in range(n):
    print(i + 1, ":", sep='', end='')
    s = input()
    exercise.append(s)

flag_time_out = False
flag_time_out_sep = False
time_out_sep = []
time_out = 0

ans = input('У вас одно время перерыва между упражнениями или для каждого разное? (y / n): ')
if ans == 'y':
    time_out = int(input('Какое время перерыва?: '))
    flag_time_out = True
else:
    flag_time_out_sep = True
    for i in range(n):
        print(i + 1,'', exercise[i], ':', sep='', end='')
        time_out_sep.append(input())


start = input("Поехали? (y): ")
if start == 'y':

    for r in range(rounds):
        print(f'Раунд: {r + 1}')

        if flag_time_out:
            for i in range(n):

                print(i + 1,'', exercise[i], ':', sep='')
                cont = input('Вы закончили свое упражнение? (y): ')

                if cont == 'y' and i < n - 1:
                    for j in range(time_out, 0, -1):
                        print(f"Осталось: {j:02}", end="\r")
                        time.sleep(1)
                    print("time out!   ")
                if cont == 'y' and i == n - 1:
                    print("Упражнения завершены!")
                    continue


        if flag_time_out_sep:
            for i in range(n):
                #print(i + 1,'', exercise[i], ':', sep='')
                for o in range(n):
                    if i == o:
                        print(i + 1,'', exercise[i], ':', sep='')
                        cont = input('Вы закончили свое упражнение? (y): ')

                        if cont == 'y' and i < n - 1:
                            for j in range(int(time_out_sep[o]), 0, -1):
                                print(f"Осталось: {j:02}", end="\r")
                                time.sleep(1)
                            print("time out!   ")

                        if cont == 'y' and i == n - 1:
                            print("Упражнения завершены!")
                            continue


        if time_flag == False:
            for y in range(time_of_round, 0, -1):
                print(f"Осталось: {y:002}", end="\r")
                time.sleep(1)
            print("Round ended!   ")
        else:
            print("Round ended!   ")



