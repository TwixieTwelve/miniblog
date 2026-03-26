import unittest
import sys


def validate_matrix_chain_input(p):
    """
    Функция для проверки корректности входных данных для задачи перемножения матриц
    Возвращает True если данные корректны, иначе выбрасывает исключение с описанием ошибки
    """
    # Проверка что p не None
    if p is None:
        raise ValueError("Ошибка: Входной массив p не может быть None")
    
    # Проверка что p - список
    if not isinstance(p, list):
        raise ValueError(f"Ошибка: p должен быть списком, получен {type(p).__name__}")
    
    # Проверка минимальной длины
    if len(p) < 2:
        raise ValueError(f"Ошибка: Недостаточно матриц. Нужно минимум 2, получено {len(p)-1 if len(p)>=1 else 0}")
    
    # Проверка что все элементы - целые положительные числа
    for i, val in enumerate(p):
        if not isinstance(val, int):
            raise ValueError(f"Ошибка: Размерность матрицы должна быть ЦЕЛЫМ числом, p[{i}] = {val} (тип: {type(val).__name__})")
        if val <= 0:
            raise ValueError(f"Ошибка: Размерность матрицы должна быть положительной, p[{i}] = {val}")
    
    # Проверка возможности перемножения матриц
    for i in range(len(p)-2):
        if p[i+1] != p[i+2]:
            raise ValueError(f"Ошибка: Матрицы не могут быть перемножены! Размерность A{i+1} = {p[i]}x{p[i+1]}, A{i+2} = {p[i+1]}x{p[i+2]}. Внутренние размерности должны совпадать.")
    
    return True


def matrix_chain_order(p):
    """
    Оригинальная функция с добавленной валидацией
    """
    try:
        validate_matrix_chain_input(p)
    except ValueError as e:
        print(f"\nОШИБКА ВАЛИДАЦИИ: {e}")
        print("Пожалуйста, проверьте корректность входных данных")
        return None, None

    n = len(p) - 1
    m = [[0] * n for _ in range(n)]
    s = [[0] * n for _ in range(n)]

    for l in range(2, n+1):
        for i in range(n-l+1):
            j = i + l - 1
            m[i][j] = sys.maxsize
            for k in range(i, j):
                q = m[i][k] + m[k+1][j] + p[i]*p[k+1]*p[j+1]
                if q < m[i][j]:
                    m[i][j] = q
                    s[i][j] = k

    return m, s


def print_optimal_parens(s, i, j):
    """
    Оригинальная функция с защитой от None
    """
    if s is None:
        print("Невозможно вывести скобки из-за ошибки в данных")
        return
    
    if i == j:
        print(f"A{i+1}", end="")
    else:
        print("(", end="")
        print_optimal_parens(s, i, s[i][j])
        print_optimal_parens(s, s[i][j] + 1, j)
        print(")", end="")


def safe_matrix_run(p, description="Запуск"):
    """
    Безопасный запуск функции с обработкой ошибок
    """
    print(f"\n{description}")
    print("-" * 50)
    print(f"Входные данные: p={p}")
    
    try:
        validate_matrix_chain_input(p)
        m, s = matrix_chain_order(p)
        
        if m is not None:
            print("\nРЕЗУЛЬТАТЫ:")
            print("Таблица m:")
            for row in m:
                print(row)
            print("\nТаблица s:")
            for row in s:
                print(row)
            print("\nМинимальное количество умножений:", m[0][len(p)-2])
            print("Оптимальная расстановка скобок:", end=" ")
            print_optimal_parens(s, 0, len(p)-2)
            print()
    except ValueError as e:
        print(f"ОШИБКА ВАЛИДАЦИИ: {e}")
    except Exception as e:
        print(f"ОШИБКА ВЫПОЛНЕНИЯ: {e}")


def parse_matrix_input():
    """
    Интерактивный ввод данных для задачи перемножения матриц
    """
    print("\n" + "="*60)
    print("ИНТЕРАКТИВНЫЙ ВВОД ДАННЫХ ДЛЯ ЗАДАЧИ ПЕРЕМНОЖЕНИЯ МАТРИЦ")
    print("="*60)
    print("\nИнструкция:")
    print("- Введите размерности матриц в виде последовательности чисел")
    print("- Например: для матриц A1(2x3), A2(3x4), A3(4x2) введите: 2 3 4 2")
    print("- Или в формате: [2,3], [3,4], [4,2] -> программа преобразует в 2 3 4 2")
    print("- Дробные числа будут вызывать ошибку")
    print("- Для выхода введите пустую строку")
    print("-"*60)
    
    try:
        user_input = input("\nВведите размерности матриц: ").strip()
        
        if not user_input:
            print("Ввод отменен")
            return None
        
        # Очистка ввода от скобок и лишних символов
        # Удаляем все [ ] ( ) и заменяем запятые на пробелы
        cleaned_input = user_input.replace('[', ' ').replace(']', ' ').replace('(', ' ').replace(')', ' ').replace(',', ' ')
        
        # Разделяем по пробелам
        parts = cleaned_input.split()
        
        if len(parts) < 3:  # Минимум 3 числа для 2 матриц (например: 2 3 4)
            print("ОШИБКА: Нужно ввести минимум 3 числа для двух матриц")
            return None
        
        # Преобразуем в целые числа
        p = []
        for i, part in enumerate(parts):
            try:
                # Проверка на дробное число
                if '.' in part:
                    raise ValueError(f"Дробное число {part} недопустимо")
                val = int(part)
                if val <= 0:
                    print(f"ОШИБКА: Размерность должна быть положительной, получено {val}")
                    return None
                p.append(val)
            except ValueError as e:
                if "Дробное" in str(e):
                    print(f"ОШИБКА: {e}")
                else:
                    print(f"ОШИБКА: '{part}' не является целым числом")
                return None
        
        # Проверка на четность количества чисел (должно быть нечетное? 
        # Для n матриц нужно n+1 чисел)
        print(f"\nРаспознано {len(p)-1} матриц:")
        for i in range(len(p)-1):
            print(f"  A{i+1}: {p[i]}x{p[i+1]}")
        
        # Проверка возможности перемножения
        valid = True
        for i in range(len(p)-2):
            if p[i+1] != p[i+2]:
                print(f"\nПРЕДУПРЕЖДЕНИЕ: Матрицы A{i+1}({p[i]}x{p[i+1]}) и A{i+2}({p[i+1]}x{p[i+2]}) не могут быть перемножены!")
                print(f"Внутренние размерности {p[i+1]} и {p[i+1]} должны совпадать.")
                valid = False
        
        if not valid:
            print("\nХотите продолжить с этими данными? (будут ошибки валидации)")
            confirm = input("Продолжить? (y/n): ").strip().lower()
            if confirm != 'y':
                return None
        
        return p
        
    except KeyboardInterrupt:
        print("\nВвод прерван пользователем")
        return None


def input_matrices_direct():
    """
    Альтернативный способ ввода - ввод пар матриц
    """
    print("\n" + "="*60)
    print("ВВОД МАТРИЦ В ФОРМАТЕ [СТРОКИ, СТОЛБЦЫ]")
    print("="*60)
    
    matrices = []
    print("\nВведите матрицы в формате: строки столбцы")
    print("Например: для матрицы 2x3 введите: 2 3")
    print("Для завершения введите пустую строку")
    
    i = 1
    while True:
        try:
            user_input = input(f"Матрица A{i} (строки столбцы): ").strip()
            if not user_input:
                if i < 2:
                    print("Нужно ввести минимум 2 матрицы!")
                    continue
                break
            
            # Разделяем по пробелам
            parts = user_input.split()
            if len(parts) != 2:
                print("ОШИБКА: Введите ровно 2 числа (строки и столбцы)")
                continue
            
            # Преобразуем в целые числа
            try:
                rows = int(parts[0])
                cols = int(parts[1])
                
                if rows <= 0 or cols <= 0:
                    print("ОШИБКА: Размерности должны быть положительными")
                    continue
                
                matrices.append((rows, cols))
                i += 1
                
            except ValueError:
                print("ОШИБКА: Введите целые числа")
                continue
                
        except KeyboardInterrupt:
            print("\nВвод прерван пользователем")
            return None
    
    # Преобразуем в формат p
    if len(matrices) < 2:
        print("ОШИБКА: Нужно минимум 2 матрицы")
        return None
    
    p = [matrices[0][0]]  # Первая строка первой матрицы
    for rows, cols in matrices:
        if p[-1] != rows:
            print(f"\nОШИБКА: Матрицы несовместимы!")
            print(f"Предыдущая матрица имеет {p[-1]} столбцов, а следующая - {rows} строк")
            print(f"Для перемножения количество столбцов предыдущей матрицы должно равняться количеству строк следующей")
            return None
        p.append(cols)
    
    print(f"\nВведено {len(matrices)} матриц:")
    for i, (rows, cols) in enumerate(matrices):
        print(f"  A{i+1}: {rows}x{cols}")
    
    print(f"Последовательность размерностей p = {p}")
    return p


# ----------- BLACK BOX ТЕСТЫ -----------
class TestMatrixChain(unittest.TestCase):

    def test_lab_example(self):
        p = [30, 35, 15, 5, 10, 20, 25]
        m, _ = matrix_chain_order(p)
        self.assertEqual(m[0][len(p)-2], 15125)


# ----------- ОСНОВНОЙ ЗАПУСК -----------
if __name__ == "__main__":

    print("=" * 60)
    print("ЗАДАЧА ПЕРЕМНОЖЕНИЯ МАТРИЦ")
    print("=" * 60)
    
    while True:
        print("\nВыберите режим работы:")
        print("1 - Запустить предустановленные тесты")
        print("2 - Интерактивный ввод (простая последовательность)")
        print("3 - Интерактивный ввод (формат [строки, столбцы])")
        print("4 - Выход")
        
        choice = input("\nВаш выбор (1/2/3/4): ").strip()
        
        if choice == '1':
            # Предустановленные тесты
            print("\n" + "=" * 60)
            print("ЗАПУСК ПРЕДУСТАНОВЛЕННЫХ ТЕСТОВ")
            print("=" * 60)

            # КОРРЕКТНЫЕ ДАННЫЕ
            correct_data = [
                {
                    'p': [30, 35, 15, 5, 10, 20, 25],
                    'desc': "КОРРЕКТНЫЕ ДАННЫЕ 1 (пример из лабораторной)"
                },
                {
                    'p': [5, 4, 6, 2, 7],
                    'desc': "КОРРЕКТНЫЕ ДАННЫЕ 2 (5 матриц)"
                },
                {
                    'p': [10, 20, 30],
                    'desc': "КОРРЕКТНЫЕ ДАННЫЕ 3 (2 матрицы)"
                }
            ]

            # НЕКОРРЕКТНЫЕ ДАННЫЕ
            incorrect_data = [
                {
                    'p': [30, 35, -15, 5, 10, 20, 25],
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 1: Отрицательная размерность"
                },
                {
                    'p': [30, 35, "15", 5, 10, 20, 25],
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 2: Строка вместо числа"
                },
                {
                    'p': [30, 35],
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 3: Всего одна матрица (нужно минимум 2)"
                },
                {
                    'p': [],
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 4: Пустой массив"
                },
                {
                    'p': [30, 35, 15, 0, 10, 20, 25],
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 5: Нулевая размерность"
                },
                {
                    'p': [30, 35, 15, 5, 10, 20, 25, None],
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 6: None в массиве"
                },
                {
                    'p': None,
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 7: Входные данные None"
                },
                {
                    'p': [30, 35, 15.5, 5, 10, 20, 25],
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 8: Дробное число (15.5)"
                },
                {
                    'p': [2, 3, 6, 4],  # Несовместимые матрицы: A1(2x3), A2(3x6), A3(6x4) - здесь 3 != 6? 
                    'desc': "НЕКОРРЕКТНЫЕ ДАННЫЕ 9: Несовместимые матрицы"
                }
            ]

            # Запуск с корректными данными
            for data in correct_data:
                safe_matrix_run(data['p'], data['desc'])

            # Запуск с некорректными данными
            for data in incorrect_data:
                safe_matrix_run(data['p'], data['desc'])

            print("\n" + "=" * 60)
            print("Запуск юнит-тестов...")
            print("=" * 60)
            unittest.main(argv=['first-arg-is-ignored'], exit=False)
            
        elif choice == '2':
            # Простой интерактивный ввод (последовательность)
            p = parse_matrix_input()
            if p is not None:
                safe_matrix_run(p, "ИНТЕРАКТИВНЫЙ ВВОД (ПОСЛЕДОВАТЕЛЬНОСТЬ)")
                
        elif choice == '3':
            # Ввод в формате [строки, столбцы]
            p = input_matrices_direct()
            if p is not None:
                safe_matrix_run(p, "ИНТЕРАКТИВНЫЙ ВВОД (ПАРЫ)")
                
        elif choice == '4':
            print("Выход из программы")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите 1, 2, 3 или 4")