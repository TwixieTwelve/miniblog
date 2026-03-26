import ctypes
from ctypes import wintypes

kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32 = ctypes.WinDLL("user32", use_last_error=True)

# Типы
LPSECURITY_ATTRIBUTES = wintypes.LPVOID
LPCTSTR = wintypes.LPCWSTR
HANDLE = wintypes.HANDLE
DWORD = wintypes.DWORD
BOOL = wintypes.BOOL

# ===============================
# 1. Создание объекта (Mutex)
# ===============================

CreateMutex = kernel32.CreateMutexW
CreateMutex.argtypes = [LPSECURITY_ATTRIBUTES, BOOL, LPCTSTR]
CreateMutex.restype = HANDLE

mutex_name = "MyTestMutex"

hMutex = CreateMutex(None, False, mutex_name)

# ===============================
# 2. Проверка создания
# ===============================

if not hMutex:
    error_code = ctypes.get_last_error()

    FormatMessage = kernel32.FormatMessageW
    FormatMessage.argtypes = [
        DWORD, wintypes.LPCVOID, DWORD, DWORD,
        wintypes.LPWSTR, DWORD, wintypes.LPVOID
    ]
    FormatMessage.restype = DWORD

    buffer = ctypes.create_unicode_buffer(1024)

    FORMAT_MESSAGE_FROM_SYSTEM = 0x00001000

    FormatMessage(
        FORMAT_MESSAGE_FROM_SYSTEM,
        None,
        error_code,
        0,
        buffer,
        1024,
        None
    )

    print("Ошибка создания объекта:")
    print(buffer.value)
    exit(1)
else:
    print("Объект создан успешно.")
    print("Handle:", hMutex)

# ===============================
# 3. Получение информации о handle
# ===============================

GetHandleInformation = kernel32.GetHandleInformation
GetHandleInformation.argtypes = [HANDLE, ctypes.POINTER(DWORD)]
GetHandleInformation.restype = BOOL

flags = DWORD()

if GetHandleInformation(hMutex, ctypes.byref(flags)):
    print("Флаги описателя:", flags.value)
else:
    print("Не удалось получить информацию о handle.")

# ===============================
# 4. Дублирование handle
# ===============================

DuplicateHandle = kernel32.DuplicateHandle
DuplicateHandle.argtypes = [
    HANDLE, HANDLE, HANDLE,
    ctypes.POINTER(HANDLE),
    DWORD, BOOL, DWORD
]
DuplicateHandle.restype = BOOL

GetCurrentProcess = kernel32.GetCurrentProcess
current_process = GetCurrentProcess()

hMutexDuplicate = HANDLE()

DUPLICATE_SAME_ACCESS = 0x00000002

result = DuplicateHandle(
    current_process,
    hMutex,
    current_process,
    ctypes.byref(hMutexDuplicate),
    0,
    False,
    DUPLICATE_SAME_ACCESS
)

if result:
    print("Handle успешно продублирован.")
    print("Новый handle:", hMutexDuplicate.value)
else:
    print("Ошибка дублирования.")
    exit(1)

# ===============================
# 5. Сравнение handle
# ===============================

if hMutex == hMutexDuplicate.value:
    print("Handle равны.")
else:
    print("Handle НЕ равны (но указывают на один объект).")

# ===============================
# 6. Закрытие первого handle
# ===============================

CloseHandle = kernel32.CloseHandle
CloseHandle.argtypes = [HANDLE]
CloseHandle.restype = BOOL

CloseHandle(hMutex)
print("Первый handle закрыт.")

# ===============================
# 7. Проверка существования объекта
# ===============================

WaitForSingleObject = kernel32.WaitForSingleObject
WaitForSingleObject.argtypes = [HANDLE, DWORD]
WaitForSingleObject.restype = DWORD

WAIT_TIMEOUT = 0x00000102

result = WaitForSingleObject(hMutexDuplicate, 0)

if result == WAIT_TIMEOUT:
    print("Объект существует (дубликат работает).")
else:
    print("Ошибка доступа к объекту.")

# ===============================
# 8. Закрытие второго handle
# ===============================

CloseHandle(hMutexDuplicate)
print("Второй handle закрыт.")

# ===============================
# 9. Проверка после закрытия
# ===============================

result = WaitForSingleObject(hMutexDuplicate, 0)

if result == 0xFFFFFFFF:
    print("Объект больше не существует или handle недействителен.")
else:
    print("Неожиданный результат.")