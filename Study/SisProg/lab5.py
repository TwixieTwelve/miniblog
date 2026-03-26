import psutil
import os
import time

def list_processes():
    print("\nСписок процессов:\n")
    for proc in psutil.process_iter(['pid', 'name']):
        print(f"PID: {proc.info['pid']:6}  NAME: {proc.info['name']}")


def show_process_info(p):
    print("\nИнформация о процессе:")
    print("Имя:", p.name())
    print("Приоритет (nice):", p.nice())
    print("Потоки:", p.num_threads())

    times = p.cpu_times()
    print("User time:", times.user)
    print("Kernel time:", times.system)


def change_priority(p):
    print("\nИзменение приоритета:")
    print("1 - ниже нормального (nice = 10)")
    print("2 - нормальный (nice = 0)")
    print("3 - выше нормального (nice = -10)")

    choice = input("Выбор: ")

    try:
        if choice == "1":
            p.nice(10)
        elif choice == "2":
            p.nice(0)
        elif choice == "3":
            p.nice(-10)  # может потребовать sudo
        else:
            print("Неверный выбор")
            return

        print("Приоритет изменён. Новый nice =", p.nice())

    except psutil.AccessDenied:
        print("Нет прав (попробуй запустить с sudo)")
    except Exception as e:
        print("Ошибка:", e)


def monitor_cpu(p):
    print("\nМониторинг CPU (Ctrl+C для выхода):\n")

    try:
        while True:
            cpu = p.cpu_percent(interval=1)
            print(f"CPU: {cpu}% | nice: {p.nice()}")
    except KeyboardInterrupt:
        print("\nВыход из мониторинга.")


if __name__ == "__main__":
    list_processes()

    pid = int(input("\nВведите PID процесса: "))

    try:
        p = psutil.Process(pid)
    except psutil.NoSuchProcess:
        print("Процесс не найден.")
        exit()

    show_process_info(p)

    change_priority(p)

    monitor_cpu(p)