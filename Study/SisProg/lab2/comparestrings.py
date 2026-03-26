# ===== UNICODE (str) =====
def comparestrings_unicode(str1: str, str2: str) -> int:
    len1 = len(str1)
    len2 = len(str2)

    if len1 < len2:
        return 1
    elif len2 < len1:
        return 2
    else:
        return 3


# ===== ANSI (bytes) =====
def comparestrings_ansi(b1: bytes, b2: bytes) -> int:
    len1 = len(b1)
    len2 = len(b2)

    if len1 < len2:
        return 1
    elif len2 < len1:
        return 2
    else:
        return 3


if __name__ == "__main__":
    print('сравнить строки')
    s1 = input("Введите первую строку: ")
    s2 = input("Введите вторую строку: ")

    print("UNICODE:", comparestrings_unicode(s1, s2))

    b1 = s1.encode("utf-8")
    b2 = s2.encode("utf-8")
    print("ANSI:", comparestrings_ansi(b1, b2))