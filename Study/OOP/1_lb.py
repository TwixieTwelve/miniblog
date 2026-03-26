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

print("=" * 60)
print("СОЗДАНИЕ ИНИЦИАЛИЗИРОВАННЫХ ОБЪЕКТОВ:")
print("=" * 60)

# Создание инициализированных объектов
print("\n1. Student - инициализированный объект:")
student_initialized = Student("Иванов", "Иван", "Иванович", "01.01.2000", 
                             "ул. Ленина, 10", "+79123456789", "Информатика", 3)
print(f"   Объект создан: {student_initialized.last_name} {student_initialized.first_name}")

print("\n2. Train - инициализированный объект:")
train_initialized = Train("Москва", "123А", "12:30", 150, 80, 120)
print(f"   Объект создан: Поезд №{train_initialized.train_number} в {train_initialized.destination}")

print("\n3. ComplexNumber - инициализированный объект:")
complex_initialized = ComplexNumber(3, 4)
print(f"   Объект создан: {complex_initialized.real} + {complex_initialized.imaginary}i")

print("\n4. Triangle - инициализированный объект:")
triangle_initialized = Triangle(3, 4, 5)
print(f"   Объект создан: стороны {triangle_initialized.a}, {triangle_initialized.b}, {triangle_initialized.c}")

print("\n" + "=" * 60)
print("СОЗДАНИЕ НЕИНИЦИАЛИЗИРОВАННЫХ ОБЪЕКТОВ:")
print("=" * 60)

# Создание неинициализированных объектов (с пустыми значениями)
print("\n1. Student - неинициализированный объект:")
student_uninitialized = Student("", "", "", "", "", "", "", 0)
print(f"   Объект создан с пустыми полями")

print("\n2. Train - неинициализированный объект:")
train_uninitialized = Train("", "", "", 0, 0, 0)
print(f"   Объект создан с нулевыми значениями")

print("\n3. ComplexNumber - неинициализированный объект:")
complex_uninitialized = ComplexNumber(0, 0)
print(f"   Объект создан: 0 + 0i")

print("\n4. Triangle - неинициализированный объект (минимальный валидный):")
triangle_uninitialized = Triangle(1, 1, 1)
print(f"   Объект создан: стороны 1, 1, 1")

print("\n" + "=" * 60)
print("ДЕМОНСТРАЦИЯ НЕВОЗМОЖНОСТИ СОЗДАНИЯ ИНИЦИАЛИЗИРОВАННОГО")
print("ОБЪЕКТА БЕЗ КОНСТРУКТОРА (на примере NoConstructorClass):")
print("=" * 60)

# Демонстрация работы с классом без конструктора
print("\n1. Создание неинициализированного объекта NoConstructorClass:")
no_constructor_empty = NoConstructorClass()
print("   Успешно создан объект без параметров")

print("\n2. Попытка создать инициализированный объект NoConstructorClass:")
print("   Код: no_constructor_with_params = NoConstructorClass('параметр1', 'параметр2')")
print("   Результат: БУДЕТ ОШИБКА - класс не имеет конструктора __init__")
print("   Ошибка: TypeError: NoConstructorClass() takes no arguments")

print("\n3. Доказательство через комментарии в коде:")
print("   # Этот код вызовет ошибку:")
print("   # obj = NoConstructorClass('данные')  # TypeError")
print("   # obj = NoConstructorClass(1, 2, 3)   # TypeError")

print("\n4. Что можно делать с объектом без конструктора:")
no_constructor_obj = NoConstructorClass()
# Добавляем поля динамически
no_constructor_obj.field1 = "Значение1"
no_constructor_obj.field2 = 123
print(f"   Динамически добавлены поля: field1='{no_constructor_obj.field1}', field2={no_constructor_obj.field2}")

print("\n" + "=" * 60)
print("ВЫВОД:")
print("=" * 60)
print("1. Классы с конструктором __init__ позволяют создавать")
print("   инициализированные объекты с параметрами")
print("2. Классы без конструктора НЕ позволяют передавать параметры")
print("   при создании объекта")
print("3. Для инициализации объектов без конструктора можно")
print("   использовать динамическое добавление полей")