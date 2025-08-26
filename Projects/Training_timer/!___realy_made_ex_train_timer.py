import time
import os
#предплечия

def clear_full():
    os.system("printf '\033c'")

exercise = ["ex 1Вращение молота с гантелью 12", "tt5 2Сжатие бублика", "tt10 22Удержание гантелей на пальце", "ro", "ex 3Подтягивание на полотонце", "ro", "ex 4Круги запястьями с гантелью", "ro"]
''' 
          "tt20 Сжатие бублика", "tt30 Удержание гантелей на пальце", "ro", "ex Подтягивание на полотонце", 
          "tt40 Удержание молотка", "ro", "tt30 Удержание гантелей на пальце", "ex Круги запястьями с гантелью", "ro"]'''


time_round = 10
time_rest = 5
rounds = [1, 1, 2]

counts_of_rounds = exercise.count("ro")

ctn_ro = 0
flag_next_round = False
ro_index = 0 #-1
round_index = 0
last_ex_flag = False
present_round = 1 #0
print("\033[35mследующее упражнение: \033[0m", exercise[0][2:])
ans = input('\033[32mначнем? (y): \033[0m')
ex = 0
if ans == 'y':
    while ex < len(exercise):
        clear_full()
        #блок наличия у упражнений класса "ex"
        if exercise[ex][:2] == 'ex':
            print("\033[36mВыполните упражнение: \033[0m", exercise[ex][2:])
            complete_ans = input("\033[32mЗакончили? (y): \033[0m")

            #если ответ "y" и следующая строка не "ro" 
            if complete_ans == 'y' and exercise[ex + 1] != 'ro':
                clear_full()
                if exercise[ex][:2] == "ex":
                    print("\033[35mследующее упражнение: \033[0m", exercise[ex + 1][2:])
                else:
                    if exercise[ex][:2] == "tt":
                        print("\033[35mследующее упражнение: \033[0m", exercise[ex + 1][4:])

                #таймер упражнения
                for j in range(time_rest, 0, -1):
                    print(f"\033[31mОсталось: {j:002}\033[0m", end="\r")
                    time.sleep(1)
                print("\033[31mtime out!   \033[0m")
                time.sleep(0.3)
                clear_full()
            else: #иначе активируем флаг следующего раунда
                last_ex_flag = True



        elif exercise[ex][:2] == 'tt':
            print("\033[36mВыполните упражнение: \033[0m", exercise[ex][4:])

            for j in range(int(exercise[ex][2:4]), 0, -1):
                print(f"\033[31mОсталось: {j:002}\033[0m", end="\r")
                time.sleep(1)
            print("\033[31mtime of exercise out!   \033[0m") 

            print("\033[31mrest!\033[0m")
            time.sleep(0.6)
            clear_full()

            if exercise[ex][:2] == "ex":
                print("\033[35mследующее упражнение: \033[0m", exercise[ex + 1][2:])
            else:
                if exercise[ex][:2] == "tt":
                    print("\033[35mследующее упражнение: \033[0m", exercise[ex + 1][4:])


            for j in range(time_rest, 0, -1):
                print(f"\033[31mОсталось: {j:002}\033[0m", end="\r")
                time.sleep(1)
            print("\033[31mtime out!   \033[0m") 
            time.sleep(0.3)
            clear_full()




        elif last_ex_flag:
            
            #если настоящий раунд меньше раундов в списке раундов
            if present_round < rounds[round_index]:
                #берем значение по умолчанию -1, ибо оно там сразу увеличивается и получается 0, то есть начало упражнений
                ex = ro_index
            else:
                #как только раунд закончился, увеличиваем round_index, теперь значения берутся из следующего раунда
                round_index += 1
                present_round = 0
                flag_next_round = True
            
            #flag_next_round активен и теперь за старт у нас берется значения последнего входа "ro"
            if flag_next_round:
                ro_index = ex
                ctn_ro += 1

            if ctn_ro < counts_of_rounds:
                print("\033[35mRound следующее упражнение: \033[0m", exercise[ex + 1][2:])
                
            for j in range(time_round, 0, -1):
                print(f"\033[31mОсталось: {j:002}\033[0m", end="\r")
                time.sleep(1)
            print("\033[31mRound ended!   \033[0m")
            time.sleep(0.3)
            clear_full()

            present_round += 1
            last_ex_flag = False
            flag_next_round = False
            
        ex += 1

