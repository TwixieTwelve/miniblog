"""
Главный файл для демонстрации работы всех классов
"""
from classes_implementation import *
import time

def demonstrate_constructors():
    """Демонстрация различных типов конструкторов"""
    print("\n" + "="*70)
    print("1. ДЕМОНСТРАЦИЯ РАЗЛИЧНЫХ ТИПОВ КОНСТРУКТОРОВ")
    print("="*70)
    
    print("\n--- Student класс ---")
    # a) Неинициализирующий конструктор без параметров
    s1 = Student.create_empty()
    print(f"  Неинициализированный: '{s1.get_full_name()}'")
    
    # b) Инициализирующий конструктор без параметров
    s2 = Student.create_default()
    print(f"  Инициализированный без параметров: {s2.get_full_name()}")
    
    # c) Конструктор со значениями по умолчанию
    s3 = Student("Сидоров", "Сидор")
    print(f"  Со значениями по умолчанию: {s3.get_full_name()}")
    
    # d) Конструктор со списком инициализации
    data = {
        "last_name": "Козлов",
        "first_name": "Иван",
        "middle_name": "Петрович",
        "birth_date": "15.05.1999",
        "address": "ул. Лесная, 5",
        "phone": "+7(111)222-33-44",
        "faculty": "Математика",
        "course": 2
    }
    s4 = Student.create_from_dict(data)
    print(f"  Из словаря: {s4.get_full_name()}")

def demonstrate_set_get():
    """Демонстрация работы set- и get-методов"""
    print("\n" + "="*70)
    print("2. ДЕМОНСТРАЦИЯ SET- И GET-МЕТОДОВ (класс Triangle)")
    print("="*70)
    
    # Создаем треугольник
    t = Triangle(3, 4, 5)
    print(f"\n  Исходный треугольник:")
    print(f"  Стороны: a={t.get_a()}, b={t.get_b()}, c={t.get_c()}")
    print(f"  Периметр: {t.get_perimeter():.2f}")
    print(f"  Площадь: {t.get_area():.2f}")
    
    # Изменяем стороны через set-методы
    print(f"\n  Изменяем стороны...")
    t.set_a(5)
    t.set_b(5)
    t.set_c(6)
    
    print(f"  Новый треугольник:")
    print(f"  Стороны: a={t.get_a()}, b={t.get_b()}, c={t.get_c()}")
    print(f"  Периметр: {t.get_perimeter():.2f}")
    print(f"  Площадь: {t.get_area():.2f}")
    
    # Демонстрация проверки в set-методах
    print(f"\n  Попытка задать некорректную сторону:")
    try:
        t.set_c(20)  # Слишком большая сторона
    except ValueError as e:
        print(f"  Ошибка: {e}")

def demonstrate_destructor():
    """Демонстрация работы деструктора (локальные и глобальные объекты)"""
    print("\n" + "="*70)
    print("3. ДЕМОНСТРАЦИЯ РАБОТЫ ДЕСТРУКТОРА")
    print("="*70)
    
    print("\n--- Глобальные объекты ---")
    # Создаем глобальные объекты (будут жить до конца программы)
    ComplexNumber.global_objects.append(ComplexNumber(10, 20))
    ComplexNumber.global_objects.append(ComplexNumber(30, 40))
    print(f"  Глобальные объекты созданы")
    
    print("\n--- Локальные объекты ---")
    def create_local_objects():
        print("  Вход в функцию - создаем локальные объекты:")
        c1 = ComplexNumber(1, 1)
        c2 = ComplexNumber(2, 2)
        c3 = ComplexNumber(3, 3)
        print("  Выход из функции - локальные объекты будут уничтожены")
    
    create_local_objects()
    
    print("\n--- Объект в блоке ---")
    print("  Создаем объект внутри блока:")
    if True:
        temp = ComplexNumber(5, 5)
        print("  Выход из блока - объект будет уничтожен")
    
    print("\n--- Объект, созданный через конструктор ---")
    c = ComplexNumber(7, 7)
    print("  Явно удаляем объект с помощью del:")
    del c
    
    print("\n  Оставшиеся глобальные объекты будут уничтожены при завершении программы")

def main():
    print("\n" + "="*70)
    print("ЛАБОРАТОРНАЯ РАБОТА №2")
    print("Отделение интерфейса от реализации и различные типы конструкторов")
    print("="*70)
    
    # Демонстрация всех пунктов
    demonstrate_constructors()
    demonstrate_set_get()
    demonstrate_destructor()
    
    print("\n" + "="*70)
    print("ИТОГИ РАБОТЫ ПРОГРАММЫ")
    print("="*70)
    print("✓ Реализовано отделение интерфейса от реализации")
    print("✓ Реализованы различные типы конструкторов:")
    print("  - Неинициализирующий конструктор без параметров")
    print("  - Инициализирующий параметрический конструктор")
    print("  - Инициализирующий конструктор без параметров")
    print("  - Конструктор со значениями по умолчанию")
    print("  - Конструктор со списком инициализации")
    print("✓ Реализован деструктор для ComplexNumber")
    print("✓ Продемонстрирована работа локальных и глобальных объектов")
    print("✓ Реализованы set- и get-методы для Triangle")

if __name__ == "__main__":
    main()