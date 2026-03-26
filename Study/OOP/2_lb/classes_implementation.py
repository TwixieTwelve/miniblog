"""
Файл реализации классов
Содержит реальную реализацию всех методов
"""
import math
from classes_interfaces import *

# 1. Класс Student с различными конструкторами
class Student(StudentInterface):
    # Глобальный счетчик объектов
    student_count = 0
    
    def __init__(self, last_name="", first_name="", middle_name="", 
                 birth_date="", address="", phone="", faculty="", course=0):
        """Инициализирующий конструктор со значениями по умолчанию"""
        self._last_name = last_name
        self._first_name = first_name
        self._middle_name = middle_name
        self._birth_date = birth_date
        self._address = address
        self._phone = phone
        self._faculty = faculty
        self._course = course
        Student.student_count += 1
        print(f"  [Student] Создан объект: {self.get_full_name()}")
    
    # Конструктор без параметров (a)
    @classmethod
    def create_empty(cls):
        """Неинициализирующий конструктор без параметров"""
        return cls()
    
    # Инициализирующий конструктор без параметров (b)
    @classmethod
    def create_default(cls):
        """Инициализирующий конструктор без параметров (со значениями по умолчанию)"""
        return cls("Петров", "Петр", "Петрович", "01.01.2000", 
                  "ул. Пушкина, 1", "+7(999)123-45-67", "Информатика", 1)
    
    # Конструктор со списком инициализации (d)
    @classmethod
    def create_from_dict(cls, data_dict):
        """Инициализирующий конструктор без параметров со списком инициализации"""
        return cls(**data_dict)
    
    # Set-методы
    def set_last_name(self, last_name):
        self._last_name = last_name
    
    def set_first_name(self, first_name):
        self._first_name = first_name
    
    def set_middle_name(self, middle_name):
        self._middle_name = middle_name
    
    def set_birth_date(self, birth_date):
        self._birth_date = birth_date
    
    def set_address(self, address):
        self._address = address
    
    def set_phone(self, phone):
        self._phone = phone
    
    def set_faculty(self, faculty):
        self._faculty = faculty
    
    def set_course(self, course):
        if 1 <= course <= 6:
            self._course = course
        else:
            raise ValueError("Курс должен быть от 1 до 6")
    
    # Get-методы
    def get_last_name(self):
        return self._last_name
    
    def get_first_name(self):
        return self._first_name
    
    def get_middle_name(self):
        return self._middle_name
    
    def get_birth_date(self):
        return self._birth_date
    
    def get_address(self):
        return self._address
    
    def get_phone(self):
        return self._phone
    
    def get_faculty(self):
        return self._faculty
    
    def get_course(self):
        return self._course
    
    def get_full_name(self):
        """Получить полное имя студента"""
        return f"{self._last_name} {self._first_name} {self._middle_name}"
    
    def get_info(self):
        """Получить полную информацию о студенте"""
        return (f"Студент: {self.get_full_name()}\n"
                f"Дата рождения: {self._birth_date}\n"
                f"Адрес: {self._address}\n"
                f"Телефон: {self._phone}\n"
                f"Факультет: {self._faculty}\n"
                f"Курс: {self._course}")

# 2. Класс Train с различными конструкторами
class Train(TrainInterface):
    def __init__(self, destination="", train_number="", departure_time="", 
                 general_seats=0, coupe_seats=0, platzkart_seats=0):
        """Инициализирующий конструктор со значениями по умолчанию"""
        self._destination = destination
        self._train_number = train_number
        self._departure_time = departure_time
        self._general_seats = general_seats
        self._coupe_seats = coupe_seats
        self._platzkart_seats = platzkart_seats
        print(f"  [Train] Создан объект: Поезд №{train_number}")
    
    # Конструктор без параметров (a)
    @classmethod
    def create_empty(cls):
        return cls()
    
    # Инициализирующий конструктор без параметров (b)
    @classmethod
    def create_default(cls):
        return cls("Москва", "001А", "08:00", 100, 50, 75)
    
    # Конструктор со списком инициализации (d)
    @classmethod
    def create_from_dict(cls, data_dict):
        return cls(**data_dict)
    
    # Set-методы
    def set_destination(self, destination):
        self._destination = destination
    
    def set_train_number(self, train_number):
        self._train_number = train_number
    
    def set_departure_time(self, departure_time):
        self._departure_time = departure_time
    
    def set_general_seats(self, seats):
        self._general_seats = seats
    
    def set_coupe_seats(self, seats):
        self._coupe_seats = seats
    
    def set_platzkart_seats(self, seats):
        self._platzkart_seats = seats
    
    # Get-методы
    def get_destination(self):
        return self._destination
    
    def get_train_number(self):
        return self._train_number
    
    def get_departure_time(self):
        return self._departure_time
    
    def get_general_seats(self):
        return self._general_seats
    
    def get_coupe_seats(self):
        return self._coupe_seats
    
    def get_platzkart_seats(self):
        return self._platzkart_seats
    
    def get_total_seats(self):
        """Получить общее количество мест"""
        return self._general_seats + self._coupe_seats + self._platzkart_seats
    
    def get_info(self):
        """Получить информацию о поезде"""
        return (f"Поезд №{self._train_number}\n"
                f"Назначение: {self._destination}\n"
                f"Время отправления: {self._departure_time}\n"
                f"Всего мест: {self.get_total_seats()}")

# 3. Класс ComplexNumber с деструктором (для пункта 3)
class ComplexNumber(ComplexNumberInterface):
    object_count = 0  # Глобальный счетчик
    global_objects = []  # Список глобальных объектов
    
    def __init__(self, real=0, imaginary=0):
        """Инициализирующий конструктор со значениями по умолчанию"""
        self._real = real
        self._imaginary = imaginary
        ComplexNumber.object_count += 1
        self.object_id = ComplexNumber.object_count
        print(f"  [ComplexNumber] Создан объект #{self.object_id}: {real} + {imaginary}i")
    
    def __del__(self):
        """Деструктор"""
        print(f"  [ComplexNumber] Уничтожен объект #{self.object_id}: {self._real} + {self._imaginary}i")
        ComplexNumber.object_count -= 1
    
    # Конструкторы
    @classmethod
    def create_empty(cls):
        return cls()
    
    @classmethod
    def create_default(cls):
        return cls(1, 1)
    
    @classmethod
    def create_from_dict(cls, data_dict):
        return cls(**data_dict)
    
    # Set-методы
    def set_real(self, real):
        self._real = real
    
    def set_imaginary(self, imaginary):
        self._imaginary = imaginary
    
    # Get-методы
    def get_real(self):
        return self._real
    
    def get_imaginary(self):
        return self._imaginary
    
    def get_module(self):
        """Получить модуль комплексного числа"""
        return math.sqrt(self._real**2 + self._imaginary**2)
    
    def __str__(self):
        sign = "+" if self._imaginary >= 0 else "-"
        return f"{self._real} {sign} {abs(self._imaginary)}i"

# 4. Класс Triangle (для демонстрации всех типов конструкторов)
class Triangle(TriangleInterface):
    def __init__(self, a=1, b=1, c=1):
        """Инициализирующий конструктор со значениями по умолчанию"""
        if self._is_valid_triangle(a, b, c):
            self._a = a
            self._b = b
            self._c = c
            print(f"  [Triangle] Создан объект со сторонами: {a}, {b}, {c}")
        else:
            raise ValueError(f"Треугольник со сторонами {a}, {b}, {c} не существует")
    
    def _is_valid_triangle(self, a, b, c):
        """Проверка существования треугольника"""
        return a + b > c and a + c > b and b + c > a
    
    # Конструктор без параметров (a)
    @classmethod
    def create_empty(cls):
        return cls(0, 0, 0)  # Специальный случай для демонстрации
    
    # Инициализирующий конструктор без параметров (b)
    @classmethod
    def create_default(cls):
        return cls(3, 4, 5)  # Египетский треугольник
    
    # Конструктор со списком инициализации (d)
    @classmethod
    def create_from_dict(cls, data_dict):
        return cls(**data_dict)
    
    # Set-методы
    def set_a(self, a):
        if self._is_valid_triangle(a, self._b, self._c):
            self._a = a
        else:
            raise ValueError("Недопустимое значение стороны a")
    
    def set_b(self, b):
        if self._is_valid_triangle(self._a, b, self._c):
            self._b = b
        else:
            raise ValueError("Недопустимое значение стороны b")
    
    def set_c(self, c):
        if self._is_valid_triangle(self._a, self._b, c):
            self._c = c
        else:
            raise ValueError("Недопустимое значение стороны c")
    
    # Get-методы
    def get_a(self):
        return self._a
    
    def get_b(self):
        return self._b
    
    def get_c(self):
        return self._c
    
    def is_valid(self):
        """Проверить, существует ли треугольник"""
        return self._is_valid_triangle(self._a, self._b, self._c)
    
    def get_area(self):
        """Вычислить площадь по формуле Герона"""
        if not self.is_valid():
            return 0
        p = self.get_perimeter() / 2
        return math.sqrt(p * (p - self._a) * (p - self._b) * (p - self._c))
    
    def get_perimeter(self):
        """Вычислить периметр"""
        return self._a + self._b + self._c