import psutil
import time

# 1. Вывод списка процессов
print("Список процессов:\n")

for proc in psutil.process_iter(['pid', 'name']):
    print(f"PID: {proc.info['pid']:6}  NAME: {proc.info['name']}")

# Выбор процесса
pid = int(input("\nВведите PID процесса: "))

try:
    p = psutil.Process(pid)

    print("\nИнформация о процессе:")
    print("Имя:", p.name())
    print("Приоритет (nice):", p.nice())
    print("Количество потоков:", p.num_threads())

    times = p.cpu_times()

    print("\nВремя работы:")
    print("User mode:", times.user, "сек")
    print("Kernel mode:", times.system, "сек")

except psutil.NoSuchProcess:
    print("Процесс не найден.")

# --------------------------------

print("\nЗагрузка CPU каждым процессом:\n")

for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
    try:
        cpu = proc.cpu_percent(interval=0.1)
        print(f"{proc.info['pid']:6} {proc.info['name'][:25]:25} CPU: {cpu}%")
    except:
        pass

# --------------------------------

print("\nЗагрузка каждого ядра CPU:")

cpu_per_core = psutil.cpu_percent(interval=1, percpu=True)

for i, load in enumerate(cpu_per_core):
    print(f"Core {i}: {load}%")




"""
В macOS используются:

POSIX

getpid() — получить PID

getpriority() — получить приоритет процесса

setpriority() — изменить приоритет

Mach API

task_info()

task_threads()

thread_info()

BSD API

sysctl() — получение информации о процессах

В Python

psutil.process_iter()

psutil.Process()

"""