import unittest


def validate_inputs(a, t, e, x, n):
    """
    Функция для проверки корректности входных данных
    Возвращает True если данные корректны, иначе выбрасывает исключение с описанием ошибки
    """
    # Проверка наличия всех аргументов
    if a is None or t is None or e is None or x is None or n is None:
        raise ValueError("Ошибка: Все входные параметры должны быть заданы")
    
    # Проверка что a и t содержат ровно 2 конвейера
    if len(a) != 2 or len(t) != 2:
        raise ValueError("Ошибка: Должно быть ровно 2 конвейера")
    
    # Проверка что все элементы a и t - списки
    if not isinstance(a[0], list) or not isinstance(a[1], list) or \
       not isinstance(t[0], list) or not isinstance(t[1], list):
        raise ValueError("Ошибка: a и t должны быть списками списков")
    
    # Проверка количества станций
    if len(a[0]) != n or len(a[1]) != n:
        raise ValueError(f"Ошибка: Должно быть {n} станций на каждом конвейере")
    
    # Проверка длины массивов переходов
    if len(t[0]) != n-1 or len(t[1]) != n-1:
        raise ValueError(f"Ошибка: Массивы переходов должны содержать {n-1} элементов")
    
    # Проверка что все значения - целые числа (int)
    for i in range(2):
        for val in a[i]:
            if not isinstance(val, int):
                raise ValueError(f"Ошибка: Время на станции должно быть ЦЕЛЫМ числом, получено {val} (тип: {type(val).__name__})")
            if val < 0:
                raise ValueError(f"Ошибка: Время не может быть отрицательным: {val}")
        for val in t[i]:
            if not isinstance(val, int):
                raise ValueError(f"Ошибка: Время перехода должно быть ЦЕЛЫМ числом, получено {val} (тип: {type(val).__name__})")
            if val < 0:
                raise ValueError(f"Ошибка: Время не может быть отрицательным: {val}")
    
    for val in e + x:
        if not isinstance(val, int):
            raise ValueError(f"Ошибка: Время входа/выхода должно быть ЦЕЛЫМ числом, получено {val} (тип: {type(val).__name__})")
        if val < 0:
            raise ValueError(f"Ошибка: Время не может быть отрицательным: {val}")
    
    return True


def fastest_way(a, t, e, x, n):
    """
    Оригинальная функция с добавленной валидацией
    """
    # ---- Проверка входных данных (валидация) ----
    if len(a) != 2 or len(t) != 2:
        raise ValueError("Должно быть ровно 2 конвейера")

    if len(a[0]) != n or len(a[1]) != n:
        raise ValueError("Некорректное число станций")

    # Массивы для хранения минимальных времен
    f1 = [0] * n
    f2 = [0] * n

    # Массивы для восстановления пути
    l1 = [0] * n
    l2 = [0] * n

    # База
    f1[0] = e[0] + a[0][0]
    f2[0] = e[1] + a[1][0]

    # Прямой ход
    for j in range(1, n):
        if f1[j-1] + a[0][j] <= f2[j-1] + t[1][j-1] + a[0][j]:
            f1[j] = f1[j-1] + a[0][j]
            l1[j] = 1
        else:
            f1[j] = f2[j-1] + t[1][j-1] + a[0][j]
            l1[j] = 2

        if f2[j-1] + a[1][j] <= f1[j-1] + t[0][j-1] + a[1][j]:
            f2[j] = f2[j-1] + a[1][j]
            l2[j] = 2
        else:
            f2[j] = f1[j-1] + t[0][j-1] + a[1][j]
            l2[j] = 1

    # Учитываем время выхода
    if f1[n-1] + x[0] <= f2[n-1] + x[1]:
        f_star = f1[n-1] + x[0]
        last_line = 1
    else:
        f_star = f2[n-1] + x[1]
        last_line = 2

    return f_star, last_line, l1, l2, f1, f2


def print_stations(l1, l2, last_line, n):
    """
    Оригинальная функция без изменений
    """
    if last_line is None:
        print("Невозможно вывести маршрут из-за ошибки в данных")
        return []
    
    line = last_line
    result = []

    for j in range(n-1, -1, -1):
        result.append((j+1, line))
        if j > 0:
            if line == 1:
                line = l1[j]
            else:
                line = l2[j]

    result.reverse()
    return result


def safe_run(a, t, e, x, n, description="Запуск"):
    """
    Безопасный запуск функции с обработкой ошибок
    """
    print(f"\n{description}")
    print("-" * 50)
    print(f"Входные данные: a={a}, t={t}, e={e}, x={x}, n={n}")
    
    try:
        # Сначала проверяем валидацию
        validate_inputs(a, t, e, x, n)
        
        # Если валидация прошла, запускаем основную функцию
        result = fastest_way(a, t, e, x, n)
        
        if result is not None:
            f_star, last_line, l1, l2, f1, f2 = result
            path = print_stations(l1, l2, last_line, n)
            print("\nРЕЗУЛЬТАТЫ:")
            print("Массив f1:", f1)
            print("Массив f2:", f2)
            print("Минимальное время:", f_star)
            print("Оптимальный маршрут:", path)
            
    except ValueError as e:
        print(f"ОШИБКА ВАЛИДАЦИИ: {e}")
    except Exception as e:
        print(f"ОШИБКА ВЫПОЛНЕНИЯ: {e}")


def parse_input_list(prompt, converter=int):
    """
    Парсит строку ввода в список целых чисел
    """
    while True:
        try:
            user_input = input(prompt).strip()
            if not user_input:
                return None
            # Разделяем по пробелам и запятым
            parts = user_input.replace(',', ' ').split()
            if not parts:
                return None
            return [converter(x) for x in parts]
        except ValueError:
            print("ОШИБКА: Введите целые числа!")
            continue


def interactive_input():
    """
    Интерактивный ввод данных для задачи о конвейере
    """
    print("\n" + "="*60)
    print("ИНТЕРАКТИВНЫЙ ВВОД ДАННЫХ ДЛЯ ЗАДАЧИ О КОНВЕЙЕРЕ")
    print("="*60)
    print("\nИнструкция:")
    print("- Вводите целые числа")
    print("- Дробные числа будут вызывать ошибку")
    print("- Можно вводить числа через пробел или запятую")
    print("- Для выхода введите пустую строку в любом поле")
    print("-"*60)
    
    try:
        # Ввод количества станций
        n_input = input("\nВведите количество станций n (целое число > 0): ").strip()
        if not n_input:
            print("Ввод отменен")
            return None, None, None, None, None
        
        n = int(n_input)
        if n <= 0:
            print("ОШИБКА: n должно быть положительным числом")
            return None, None, None, None, None
        
        # Ввод времени на конвейере 1
        print(f"\nВведите время на {n} станциях конвейера 1 (целые числа):")
        a1 = parse_input_list("> ")
        if a1 is None:
            print("Ввод отменен")
            return None, None, None, None, None
        if len(a1) != n:
            print(f"ОШИБКА: Должно быть ровно {n} чисел")
            return None, None, None, None, None
        
        # Ввод времени на конвейере 2
        print(f"\nВведите время на {n} станциях конвейера 2 (целые числа):")
        a2 = parse_input_list("> ")
        if a2 is None:
            print("Ввод отменен")
            return None, None, None, None, None
        if len(a2) != n:
            print(f"ОШИБКА: Должно быть ровно {n} чисел")
            return None, None, None, None, None
        
        # Ввод времени перехода с конвейера 1
        print(f"\nВведите {n-1} времени перехода с конвейера 1 на 2 (целые числа):")
        t1 = parse_input_list("> ")
        if t1 is None:
            print("Ввод отменен")
            return None, None, None, None, None
        if len(t1) != n-1:
            print(f"ОШИБКА: Должно быть ровно {n-1} чисел")
            return None, None, None, None, None
        
        # Ввод времени перехода с конвейера 2
        print(f"\nВведите {n-1} времени перехода с конвейера 2 на 1 (целые числа):")
        t2 = parse_input_list("> ")
        if t2 is None:
            print("Ввод отменен")
            return None, None, None, None, None
        if len(t2) != n-1:
            print(f"ОШИБКА: Должно быть ровно {n-1} чисел")
            return None, None, None, None, None
        
        # Ввод времени входа
        print("\nВведите время входа на конвейер 1 и 2 (2 целых числа):")
        e_input = parse_input_list("> ")
        if e_input is None:
            print("Ввод отменен")
            return None, None, None, None, None
        if len(e_input) != 2:
            print("ОШИБКА: Должно быть ровно 2 числа")
            return None, None, None, None, None
        
        # Ввод времени выхода
        print("\nВведите время выхода с конвейера 1 и 2 (2 целых числа):")
        x_input = parse_input_list("> ")
        if x_input is None:
            print("Ввод отменен")
            return None, None, None, None, None
        if len(x_input) != 2:
            print("ОШИБКА: Должно быть ровно 2 числа")
            return None, None, None, None, None
        
        # Формируем структуры данных
        a = [a1, a2]
        t = [t1, t2]
        e = e_input
        x = x_input
        
        return a, t, e, x, n
        
    except ValueError as e:
        print(f"ОШИБКА ВВОДА: {e}")
        return None, None, None, None, None
    except KeyboardInterrupt:
        print("\nВвод прерван пользователем")
        return None, None, None, None, None


# ----------- BLACK BOX ТЕСТЫ -----------
class TestAssemblyLine(unittest.TestCase):

    def test_lab_example(self):
        a = [[7, 9, 3, 4, 8, 4],
             [8, 5, 6, 4, 5, 7]]
        t = [[2, 3, 1, 3, 4],
             [2, 1, 2, 2, 1]]
        e = [2, 4]
        x = [3, 2]
        n = 6

        f_star, _, _, _, _, _ = fastest_way(a, t, e, x, n)

        # black box — проверяем только итог
        self.assertEqual(f_star, 38)


# ----------- ОСНОВНОЙ ЗАПУСК -----------
if __name__ == "__main__":

    print("=" * 60)
    print("ЗАДАЧА О КОНВЕЙЕРЕ")
    print("=" * 60)
    
    while True:
        print("\nВыберите режим работы:")
        print("1 - Запустить предустановленные тесты")
        print("2 - Интерактивный ввод данных")
        print("3 - Выход")
        
        choice = input("\nВаш выбор (1/2/3): ").strip()
        
        if choice == '1':
            # Предустановленные тесты
            print("\n" + "=" * 60)
            print("ЗАПУСК ПРЕДУСТАНОВЛЕННЫХ ТЕСТОВ")
            print("=" * 60)

            # КОРРЕКТНЫЕ ДАННЫЕ
            correct_data = [
                {
                    'a': [[7, 9, 3, 4, 8, 4], [8, 5, 6, 4, 5, 7]],
                    't': [[2, 3, 1, 3, 4], [2, 1, 2, 2, 1]],
                    'e': [2, 4],
                    'x': [3, 2],
                    'n': 6,
                    'desc': "КОРРЕКТНЫЕ ДАННЫЕ (пример из лабораторной)"
                }
            ]

            # НЕКОРРЕКТНЫЕ ДАННЫЕ
            incorrect_data = [
                {
                    'a': [[7, 9, 3, -1, 8, 4], [8, 5, 6, 4, 5, 7]],
                    't': [[2, 3, 1, 3, 4], [2, 1, 2, 2, 1]],
                    'e': [2, 4],
                    'x': [3, 2],
                    'n': 6,
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 1: Отрицательное время"
                },
                {
                    'a': [[7, 9, 3, 4, 8, 4], [8, 5, 6, "4", 5, 7]],
                    't': [[2, 3, 1, 3, 4], [2, 1, 2, 2, 1]],
                    'e': [2, 4],
                    'x': [3, 2],
                    'n': 6,
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 2: Строка вместо числа"
                },
                {
                    'a': [[7, 9, 3], [8, 5, 6]],
                    't': [[2, 3], [2, 1]],
                    'e': [2, 4],
                    'x': [3, 2],
                    'n': 3,
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 3: Разное количество станций на конвейерах"
                },
                {
                    'a': [[7, 9, 3, 4, 8, 4], [8, 5, 6, 4, 5, 7]],
                    't': [[2, 3, 1, 3], [2, 1, 2, 2]],
                    'e': [2, 4],
                    'x': [3, 2],
                    'n': 6,
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 4: Неправильная длина массива переходов"
                },
                {
                    'a': [[7, 9, 3, 4, 8, 4], [8, 5, 6, 4, 5, 7]],
                    't': [[2, 3, 1, 3, 4], [2, 1, 2, 2, 1]],
                    'e': ["2", 4],
                    'x': [3, 2],
                    'n': 6,
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 5: Строка в массиве e"
                },
                {
                    'a': [[7, 9, 3.5, 4, 8, 4], [8, 5, 6, 4, 5, 7]],
                    't': [[2, 3, 1, 3, 4], [2, 1, 2, 2, 1]],
                    'e': [2, 4],
                    'x': [3, 2],
                    'n': 6,
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 6: Дробное время (3.5)"
                },
                {
                    'a': None,
                    't': [[2, 3, 1, 3, 4], [2, 1, 2, 2, 1]],
                    'e': [2, 4],
                    'x': [3, 2],
                    'n': 6,
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 7: None в качестве входных данных"
                }
            ]

            # Запуск с корректными данными
            for data in correct_data:
                safe_run(data['a'], data['t'], data['e'], data['x'], data['n'], data['desc'])

            # Запуск с некорректными данными
            for data in incorrect_data:
                safe_run(data['a'], data['t'], data['e'], data['x'], data['n'], data['desc'])

            print("\n" + "=" * 60)
            print("Запуск юнит-тестов...")
            print("=" * 60)
            unittest.main(argv=['first-arg-is-ignored'], exit=False)
            
        elif choice == '2':
            # Интерактивный ввод
            a, t, e, x, n = interactive_input()
            if a is not None:
                safe_run(a, t, e, x, n, "ИНТЕРАКТИВНЫЙ ВВОД")
                
        elif choice == '3':
            print("Выход из программы")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите 1, 2 или 3")