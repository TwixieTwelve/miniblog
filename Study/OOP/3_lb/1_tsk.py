import math

# 1. Класс Student
class Student:
    def __init__(self, last_name, first_name, middle_name, birth_date, 
                 address, phone, faculty, course):
        self.last_name = last_name
        self.first_name = first_name
        self.middle_name = middle_name
        self.birth_date = birth_date
        self.address = address
        self.phone = phone
        self.faculty = faculty
        self.course = course

# 2. Класс Train
class Train:
    def __init__(self, destination, train_number, departure_time, 
                 general_seats, coupe_seats, platzkart_seats):
        self.destination = destination
        self.train_number = train_number
        self.departure_time = departure_time
        self.general_seats = general_seats
        self.coupe_seats = coupe_seats
        self.platzkart_seats = platzkart_seats

# 3. Класс ComplexNumber
class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

# 4. Класс Triangle
class Triangle:
    def __init__(self, a, b, c):
        if a + b > c and a + c > b and b + c > a:
            self.a = a
            self.b = b
            self.c = c
        else:
            raise ValueError("Треугольник не существует")

# 5. Класс без конструктора для демонстрации
class NoConstructorClass:
    pass

print("\n" + "=" * 60)
print("ЗАДАНИЕ 1")
print("=" * 60)

# 1. Массив из 5 динамических объектов класса ComplexNumber (класс c)
complex_array = [
    ComplexNumber(1, 2),
    ComplexNumber(3, 4),
    ComplexNumber(5, 6),
    ComplexNumber(7, 8),
    ComplexNumber(9, 10)
]

print("\nМассив из 5 динамических объектов ComplexNumber:")
for i, obj in enumerate(complex_array):
    print(f"Объект {i + 1}: {obj.real} + {obj.imaginary}i")

# 2. Неинициализированный статический объект класса Triangle (класс d)
triangle_static = Triangle(1, 1, 1)  # минимально валидный

print("\nНеинициализированный (условно) статический объект Triangle:")
print(f"Стороны: {triangle_static.a}, {triangle_static.b}, {triangle_static.c}")


'''
В Python все объекты создаются динамически

Список complex_array хранит ссылки на объекты (аналог массива указателей)

triangle_static — обычный объект, созданный отдельно (условно статический)
'''