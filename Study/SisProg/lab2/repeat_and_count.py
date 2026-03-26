# ===== UNICODE (str) =====
def repeat_and_count_unicode(s: str):
    print(f"{s}, {s}, {s}")
    print("Количество символов:", len(s))


# ===== ANSI (bytes) =====
def repeat_and_count_ansi(b: bytes):
    print((b + b", " + b + b", " + b).decode("utf-8"))
    print("Количество байтов:", len(b))


if __name__ == "__main__":
    text = input("Введите строку: ")

    print("=== UNICODE ===")
    repeat_and_count_unicode(text)

    print("=== ANSI ===")
    ansi_bytes = text.encode("utf-8")
    repeat_and_count_ansi(ansi_bytes)