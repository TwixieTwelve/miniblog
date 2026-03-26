import subprocess
import time

current_time = time.strftime("%H:%M:%S")

subprocess.run([
    "osascript",
    "-e",
    f'display dialog "Текущее время: {current_time}" buttons {{"OK"}}'
])
