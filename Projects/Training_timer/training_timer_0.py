import time

n = int(input('How much exercise do you have?: '))
exercise = []
for i in range(n):
    print(i + 1, ":", sep='', end='')
    s = input()
    exercise.append(s)

flag_time_out = False
flag_time_out_sep = False
time_out_sep = []
ans = input('do you have one time-out for all exercise?: ')
if ans == 'y':
    time_out = int(input('how much time?: '))
    flag_time_out = True
else:
    flag_time_out_sep = True
    for i in range(n):
        print(i + 1,'', exercise[i], ':', sep='', end='')
        time_out_sep.append(input())


start = input("let's start?: ")
if start == 'y':
    if flag_time_out:
        for i in range(n):
            print(i + 1,'', exercise[i], ':', sep='')
            for j in range(time_out, 0, -1):
                print(f"Осталось: {j:02}", end="\r")
                time.sleep(1)
            print("time out!   ")

    if flag_time_out_sep:
        for i in range(n):
            #print(i + 1,'', exercise[i], ':', sep='')
            for o in range(n):
                if i == o:
                    print(i + 1,'', exercise[i], ':', sep='')
                    for j in range(int(time_out_sep[o]), 0, -1):
                        print(f"Осталось: {j:02}", end="\r")
                        time.sleep(1)
                    print("time out!   ")


