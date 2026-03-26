class Node:
    def __init__(self, key):
        self.key = key
        self.color = "red"
        self.left = None
        self.right = None
        self.parent = None


class RedBlackTree:
    def __init__(self):
        self.NIL = Node(0)
        self.NIL.color = "black"
        self.root = self.NIL

    # -----------------------
    # Повороты
    # -----------------------
    def left_rotate(self, x):
        y = x.right
        x.right = y.left

        if y.left != self.NIL:
            y.left.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, x):
        y = x.left
        x.left = y.right

        if y.right != self.NIL:
            y.right.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y

        y.right = x
        x.parent = y

    # -----------------------
    # Вставка
    # -----------------------
    def insert(self, key):
        node = Node(key)
        node.left = self.NIL
        node.right = self.NIL

        parent = None
        current = self.root

        while current != self.NIL:
            parent = current
            if node.key < current.key:
                current = current.left
            else:
                current = current.right

        node.parent = parent

        if parent is None:
            self.root = node
        elif node.key < parent.key:
            parent.left = node
        else:
            parent.right = node

        node.color = "red"

        self.fix_insert(node)

    # -----------------------
    # Балансировка
    # -----------------------
    def fix_insert(self, k):
        while k.parent and k.parent.color == "red":

            if k.parent == k.parent.parent.left:
                uncle = k.parent.parent.right

                if uncle.color == "red":
                    # случай 1
                    k.parent.color = "black"
                    uncle.color = "black"
                    k.parent.parent.color = "red"
                    k = k.parent.parent
                else:
                    if k == k.parent.right:
                        # случай 2
                        k = k.parent
                        self.left_rotate(k)

                    # случай 3
                    k.parent.color = "black"
                    k.parent.parent.color = "red"
                    self.right_rotate(k.parent.parent)

            else:
                uncle = k.parent.parent.left

                if uncle.color == "red":
                    k.parent.color = "black"
                    uncle.color = "black"
                    k.parent.parent.color = "red"
                    k = k.parent.parent
                else:
                    if k == k.parent.left:
                        k = k.parent
                        self.right_rotate(k)

                    k.parent.color = "black"
                    k.parent.parent.color = "red"
                    self.left_rotate(k.parent.parent)

        self.root.color = "black"

    # -----------------------
    # Печать дерева
    # -----------------------
    def print_tree(self, node, indent="", last=True):
        if node != self.NIL:
            print(indent, end="")

            if last:
                print("R----", end="")
                indent += "     "
            else:
                print("L----", end="")
                indent += "|    "

            print(f"{node.key} ({node.color})")
            self.print_tree(node.left, indent, False)
            self.print_tree(node.right, indent, True)


# -----------------------
# Меню
# -----------------------

def menu():
    tree = RedBlackTree()

    while True:
        print("\n1. Добавить узел")
        print("2. Загрузить из файла")
        print("3. Показать дерево")
        print("0. Выход")

        choice = input("Выбор: ")

        if choice == "1":
            val = int(input("Введите число: "))
            tree.insert(val)

        elif choice == "2":
            filename = input("Имя файла: ")
            with open(filename) as f:
                for line in f:
                    tree.insert(int(line.strip()))

        elif choice == "3":
            tree.print_tree(tree.root)

        elif choice == "0":
            break

        else:
            print("Ошибка")


menu()

#google_chat