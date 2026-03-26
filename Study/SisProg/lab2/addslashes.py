# ===== UNICODE (str) =====
def addslashes_unicode(s: str) -> str:
    result = ""
    for ch in s:
        if ch == "'" or ch == '"':
            result += "\\"
        result += ch
    return result


# ===== ANSI (bytes) =====
def addslashes_ansi(b: bytes) -> bytes:
    result = bytearray()

    for byte in b:
        if byte == ord("'") or byte == ord('"'):
            result.append(ord('\\'))
        result.append(byte)

    return bytes(result)


if __name__ == "__main__":
    text = input("Введите строку (слеши доб): ")

    print("UNICODE:", addslashes_unicode(text))

    ansi_bytes = text.encode("utf-8")
    print("ANSI:", addslashes_ansi(ansi_bytes).decode("utf-8"))