print("\n" + "=" * 60)
print("ЗАДАНИЕ 2")
print("=" * 60)

class Matrix:
    def __init__(self, rows):
        self.rows = rows
        self.n = len(rows)
        self.m = len(rows[0])

    def __add__(self, other):
        if self.n != other.n or self.m != other.m:
            raise ValueError("Матрицы должны быть одинакового размера")

        result = []
        for i in range(self.n):
            row = []
            for j in range(self.m):
                row.append(self.rows[i][j] + other.rows[i][j])
            result.append(row)

        return Matrix(result)

    def print_matrix(self):
        for row in self.rows:
            print(row)


# Создаем две матрицы
matrix1 = Matrix([[1, 2], 
                  [3, 4]])

matrix2 = Matrix([[5, 6], 
                  [7, 8]])

print("\nМатрица 1:")
matrix1.print_matrix()

print("\nМатрица 2:")
matrix2.print_matrix()

# Складываем
matrix_sum = matrix1 + matrix2

print("\nРезультат сложения:")
matrix_sum.print_matrix()

'''
Создан класс Matrix

Реализован перегруженный оператор __add__

Добавлена проверка размерности матриц

Возвращается новый объект Matrix
'''