class ComplexNumber:

    # Конструктор
    def __init__(self, real=0, imag=0):
        self.real = real
        self.imag = imag

    # Деструктор
    def __del__(self):
        print(f"Объект {self.real}+{self.imag}i уничтожен")

    # Оператор +
    def __add__(self, other):
        return ComplexNumber(
            self.real + other.real,
            self.imag + other.imag
        )

    # Оператор +=
    def __iadd__(self, other):
        self.real += other.real
        self.imag += other.imag
        return self

    # Бинарный -
    def __sub__(self, other):
        return ComplexNumber(
            self.real - other.real,
            self.imag - other.imag
        )

    # Унарный -
    def __neg__(self):
        return ComplexNumber(-self.real, -self.imag)

    # Умножение *
    def __mul__(self, other):
        real = self.real * other.real - self.imag * other.imag
        imag = self.real * other.imag + self.imag * other.real
        return ComplexNumber(real, imag)

    # Сравнение ==
    def __eq__(self, other):
        return self.real == other.real and self.imag == other.imag

    # Аналог <<
    def __str__(self):
        return f"{self.real} + {self.imag}i"
    



a = ComplexNumber(2, 3)
b = ComplexNumber(1, 4)

print("a =", a)
print("b =", b)

print("a + b =", a + b)

a += b
print("a += b:", a)

print("a - b =", a - b)

print("-a =", -a)

print("a * b =", a * b)

print("a == b:", a == b)