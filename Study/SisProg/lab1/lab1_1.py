import subprocess
import time

# Получаем время загрузки системы (в секундах Unix)
boot_time = int(
    subprocess.check_output(
        "sysctl -n kern.boottime | awk '{print $4}' | sed 's/,//'",
        shell=True
    ).decode().strip()
)

now = int(time.time())
diff = now - boot_time

days = diff // 86400
hours = (diff % 86400) // 3600
minutes = (diff % 3600) // 60
seconds = diff % 60

print(f"Время работы системы: {days} суток, {hours} часов, {minutes} минут, {seconds} секунд")
