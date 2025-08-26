import time
#предплечия
'''
exercise = [1, "ex Вращение молота с гантелью 12", "ex Подъем гантели обратным хватом на бицепс", 
          "tt20 Сжатие бублика", "tt30 Удержание гантелей на пальце", "end"]
exercise1 = [1, "ex Подтягивание на полотонце", "tt40 Удержание молотка", "end"]
exercise2 = [1, "tt30 Удержание гантелей на пальце", "ex Круги запястьями с гантелью", "end"]

time_round = 120
time_rest = 45
'''

exercise = ["ex Вращение молота с гантелью 12", 
          "tt10 Сжатие бублика", "end"]
exercise1 = ["ex Подтягивание на полотонце", "tt4 Удержание молотка", "end"]
exercise2 = ["tt8 Удержание гантелей на пальце", "ex Круги запястьями с гантелью", "end"]

time_round = 15
time_rest = 5
rounds = [4, 2, 3]
round_count = 0
round_flag = False

for i in range(rounds[0]):
    for ex in range(len(exercise)):
        if ex == 'end':
            print("dfhkdjhksdjhkfjghdkjghkldfjhglkfdjhglkdjfhgklhdfkl")
            for j in range(time_round, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("Round ended!   ") 
        
        if exercise[ex][:2] == "ex":
                print(exercise[ex][2:])
                cont = input('Вы закончили свое упражнение? (y): ')

                if cont == 'y' and exercise[ex + 1] != "ro":
                    for j in range(time_rest, 0, -1):
                        print(f"Осталось: {j:02}", end="\r")
                        time.sleep(1)
                    print("time out!   ")

        if exercise[ex][:2] == "tt":
            print(exercise[ex][2:])
            for j in range(int(exercise[ex][2:4]), 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time of exercise out!   ") 

            print("rest!")

            for j in range(time_rest, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time out!   ") 





for i in range(rounds[1]):
    for ex in range(len(exercise1)):
        if ex == 'end':
            for j in range(time_round, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time out!   ") 
        
        if exercise1[ex][:2] == "ex":
                print(exercise[ex][2:])
                cont = input('Вы закончили свое упражнение? (y): ')

                if cont == 'y' and exercise1[ex + 1] != "ro":
                    for j in range(time_rest, 0, -1):
                        print(f"Осталось: {j:02}", end="\r")
                        time.sleep(1)
                    print("time out!   ")

        if exercise1[ex][:2] == "tt":
            print(exercise[ex][2:])
            for j in range(int(exercise[ex][2:4]), 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time of exercise out!   ") 

            print("rest!")

            for j in range(time_rest, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time out!   ") 






for i in range(rounds[2]):
    for ex in range(len(exercise2)):
        if ex == 'end':
            for j in range(time_round, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time out!   ") 
        
        if exercise2[ex][:2] == "ex":
                print(exercise[ex][2:])
                cont = input('Вы закончили свое упражнение? (y): ')

                if cont == 'y' and exercise2[ex + 1] != "ro":
                    for j in range(time_rest, 0, -1):
                        print(f"Осталось: {j:02}", end="\r")
                        time.sleep(1)
                    print("time out!   ")

        if exercise2[ex][:2] == "tt":
            print(exercise[ex][2:])
            for j in range(int(exercise[ex][2:4]), 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time of exercise out!   ") 

            print("rest!")

            for j in range(time_rest, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time out!   ") 



