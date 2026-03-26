# ===== UNICODE (str) =====
def ltrim_unicode(s: str) -> str:
    i = 0
    while i < len(s) and s[i] == " ":
        i += 1
    return s[i:]


# ===== ANSI (bytes) =====
def ltrim_ansi(b: bytes) -> bytes:
    i = 0
    while i < len(b) and b[i] == ord(' '):
        i += 1
    return b[i:]


if __name__ == "__main__":
    text = input("Введите строку (удаляет пробелы): ")

    print("UNICODE:", ltrim_unicode(text))

    ansi_bytes = text.encode("utf-8")
    print("ANSI:", ltrim_ansi(ansi_bytes).decode("utf-8"))