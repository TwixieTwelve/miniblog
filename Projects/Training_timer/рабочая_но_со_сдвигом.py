import time
#предплечия

exercise = ["ex 1Вращение молота с гантелью 12", "ex 2Подъем гантели обратным хватом на бицепс", "ro", "ex 3Подтягивание на полотонце", "ro", "ex 4Круги запястьями с гантелью", "ro"]
''' 
          "tt20 Сжатие бублика", "tt30 Удержание гантелей на пальце", "ro", "ex Подтягивание на полотонце", 
          "tt40 Удержание молотка", "ro", "tt30 Удержание гантелей на пальце", "ex Круги запястьями с гантелью", "ro"]'''


time_round = 3
time_rest = 2
rounds = [2, 1, 3]
#round_count = 0
#round_flag = False

#counts_of_rounds = exercise.count("ro")

#count_completed_rounds = 0


flag_next_round = False
ro_index = 2
round_index = 0
last_ex_flag = False
present_round = 2
ans = input('начнем? (y): ')
ex = 0
if ans == 'y':
    #for ex in range(len(exercise)):
    while ex < len(exercise):
        if exercise[ex] != "ro":
            if exercise[ex][:2] == 'ex':
                #print('seccess!')
                print("!!!упражнение: ", exercise[ex][2:])
                complete_ans = input("Закончили упражнение? (y): ")
                if complete_ans == 'y' and exercise[ex + 1] != 'ro':
                    print("следующее упражнение: ", exercise[ex + 1][2:])
                    for j in range(time_rest, 0, -1):
                        print(f"Осталось: {j:02}", end="\r")
                        time.sleep(1)
                    print("time out!   ")
                else:
                    last_ex_flag = True
                    #continue
                
        elif exercise[ex] == "ro" or last_ex_flag:
            
            print('ro_index', ro_index)

            if present_round <= rounds[round_index - 2]:
                ex = ro_index
            else:
                round_index += 1
                present_round = 1
                flag_next_round = True
            
            if flag_next_round:
                ro_index = ex
            print("Round следующее упражнение: ", exercise[ex + 1][2:])
            for j in range(time_round, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("Round ended!   ")

            present_round += 1
            #print('present_round', present_round)
            #print('rounds[0 + 1]', rounds[0 + 1])
            last_ex_flag = False
            flag_next_round = False
            
        ex += 1
        #print('ex', ex)








'''
ex = 0
while ex < len(exercise):


    if exercise[ex] == "ro":
        round_count += 1
        round_flag = True
        real_time_round = rounds[round_count - 1]

    elif count_completed_rounds < real_time_round:
        ex = 



    if 0 < round_count <= counts_of_rounds:
        
            

        if exercise[ex][:2] == "ex":
            print(ex)
            cont = input('Вы закончили свое упражнение? (y): ')

            if cont == 'y' and exercise[ex + 1] != "ro":
                for j in range(time_rest, 0, -1):
                    print(f"Осталось: {j:02}", end="\r")
                    time.sleep(1)
                print("time out!   ")

        if exercise[ex][:2] == "tt":
            print(ex)
            for j in range(exercise[ex][2:4], 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time of exercise out!   ") 

            print("rest!")

            for j in range(time_rest, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time out!   ") 

    ex += 1
    '''