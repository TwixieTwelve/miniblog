class LongInteger:

    # Конструктор
    def __init__(self, value):
        self.value = int(value)

    # Деструктор
    def __del__(self):
        print(f"Объект {self.value} удалён")

    # +
    def __add__(self, other):
        return LongInteger(self.value + other.value)

    # *
    def __mul__(self, other):
        return LongInteger(self.value * other.value)

    # <
    def __lt__(self, other):
        return self.value < other.value

    # вывод <<
    def __str__(self):
        return str(self.value)

    # факториал !
    def factorial(self):
        result = 1
        for i in range(1, self.value + 1):
            result *= i
        return LongInteger(result)

    # длина числа
    def length(self):
        return len(str(abs(self.value)))

    # количество единиц в разряде
    def ones_in_digit(self, digit):
        s = str(abs(self.value))
        return s.count(str(digit))
    





a = LongInteger(12345)
b = LongInteger(100)

print("a =", a)
print("b =", b)

print("a + b =", a + b)

print("a * b =", a * b)

print("a < b:", a < b)

print("Факториал 5 =", LongInteger(5).factorial())

print("Длина числа a =", a.length())

print("Количество цифры 1:", a.ones_in_digit(1))