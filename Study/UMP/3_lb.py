from collections import deque


class Graph:
    def __init__(self):
        # приватное поле хранения графа (список смежности)
        self.__adj_list = {}

    # ---------------------------
    # Добавление вершины
    # ---------------------------
    def add_vertex(self, v):
        if v not in self.__adj_list:
            self.__adj_list[v] = []
            print(f"Вершина {v} добавлена.")
        else:
            print("Такая вершина уже существует.")

    # ---------------------------
    # Удаление вершины
    # ---------------------------
    def remove_vertex(self, v):
        if v in self.__adj_list:
            self.__adj_list.pop(v)

            for node in self.__adj_list:
                if v in self.__adj_list[node]:
                    self.__adj_list[node].remove(v)

            print(f"Вершина {v} удалена.")
        else:
            print("Вершина не найдена.")

    # ---------------------------
    # Добавление ребра
    # ---------------------------
    def add_edge(self, v1, v2):
        if v1 in self.__adj_list and v2 in self.__adj_list:
            self.__adj_list[v1].append(v2)
            self.__adj_list[v2].append(v1)  # неориентированный граф
            print("Ребро добавлено.")
        else:
            print("Одна из вершин не существует.")

    # ---------------------------
    # Просмотр списка смежности
    # ---------------------------
    def show_graph(self):
        print("\nСписок смежности:")
        for v in self.__adj_list:
            print(v, "->", self.__adj_list[v])

    # ---------------------------
    # BFS (обход в ширину)
    # ---------------------------
    def bfs(self, start):
        if start not in self.__adj_list:
            print("Вершина не существует")
            return

        visited = set()
        queue = deque([start])

        print("BFS обход:")

        while queue:
            v = queue.popleft()

            if v not in visited:
                print(v, end=" ")
                visited.add(v)

                for neighbor in self.__adj_list[v]:
                    if neighbor not in visited:
                        queue.append(neighbor)

        print()

    # ---------------------------
    # DFS (обход в глубину)
    # ---------------------------
    def dfs(self, start, visited=None):

        if visited is None:
            visited = set()
            print("DFS обход:")

        visited.add(start)
        print(start, end=" ")

        for neighbor in self.__adj_list[start]:
            if neighbor not in visited:
                self.dfs(neighbor, visited)

    # ---------------------------
    # Матрица смежности
    # ---------------------------
    def adjacency_matrix(self):

        vertices = list(self.__adj_list.keys())
        size = len(vertices)

        matrix = [[0] * size for _ in range(size)]

        for i in range(size):
            for j in self.__adj_list[vertices[i]]:
                index = vertices.index(j)
                matrix[i][index] = 1

        return matrix, vertices

    # ---------------------------
    # Алгоритм Уоршелла
    # ---------------------------
    def warshall(self):

        matrix, vertices = self.adjacency_matrix()

        n = len(matrix)

        # алгоритм Уоршелла
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    matrix[i][j] = matrix[i][j] or (matrix[i][k] and matrix[k][j])

        print("\nМатрица транзитивного замыкания:")

        print("   ", vertices)
        for i in range(n):
            print(vertices[i], matrix[i])


# ---------------------------
# Меню программы
# ---------------------------

def menu():

    g = Graph()

    while True:

        print("\nМеню:")
        print("1. Добавить вершину")
        print("2. Удалить вершину")
        print("3. Добавить ребро")
        print("4. Показать граф")
        print("5. BFS")
        print("6. DFS")
        print("7. Алгоритм Уоршелла")
        print("0. Выход")

        choice = input("Выбор: ")

        if choice == "1":
            v = input("Введите вершину: ")
            g.add_vertex(v)

        elif choice == "2":
            v = input("Введите вершину: ")
            g.remove_vertex(v)

        elif choice == "3":
            v1 = input("Первая вершина: ")
            v2 = input("Вторая вершина: ")
            g.add_edge(v1, v2)

        elif choice == "4":
            g.show_graph()

        elif choice == "5":
            start = input("Начальная вершина: ")
            g.bfs(start)

        elif choice == "6":
            start = input("Начальная вершина: ")
            g.dfs(start)
            print()

        elif choice == "7":
            g.warshall()

        elif choice == "0":
            break

        else:
            print("Неверный ввод")


menu()