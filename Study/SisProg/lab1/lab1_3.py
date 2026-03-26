import getpass
import subprocess

user = getpass.getuser()
computer = subprocess.check_output(
    ["scutil", "--get", "ComputerName"]
).decode().strip()

print(f"Имя компьютера: {computer}")
print(f"Пользователь: {user}")
