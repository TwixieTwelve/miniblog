import math

# --------------------
# Класс Точка
# --------------------
class Point:
    def __init__(self, x=0, y=0):
        self.__x = x   # private
        self.__y = y

    # getters
    def get_x(self):
        return self.__x

    def get_y(self):
        return self.__y

    # setters
    def set_x(self, x):
        self.__x = x

    def set_y(self, y):
        self.__y = y

    # вывод
    def print(self):
        print(f"Точка: ({self.__x}, {self.__y})")


# --------------------
# Класс Окружность (наследование public)
# --------------------
class Circle(Point):
    def __init__(self, x=0, y=0, radius=1):
        super().__init__(x, y)
        self.__radius = radius

    # getter
    def get_radius(self):
        return self.__radius

    # setter (с проверкой целостности)
    def set_radius(self, radius):
        if radius > 0:
            self.__radius = radius
        else:
            raise ValueError("Радиус должен быть положительным")

    # площадь круга
    def area(self):
        return math.pi * self.__radius ** 2

    # вывод
    def print(self):
        print(f"Окружность: центр=({self.get_x()}, {self.get_y()}), радиус={self.__radius}")


# --------------------
# Класс Цилиндр
# --------------------
class Cylinder(Circle):
    def __init__(self, x=0, y=0, radius=1, height=1):
        super().__init__(x, y, radius)
        self.__height = height

    # getter
    def get_height(self):
        return self.__height

    # setter
    def set_height(self, height):
        if height > 0:
            self.__height = height
        else:
            raise ValueError("Высота должна быть положительной")

    # ПЕРЕОПРЕДЕЛЕНИЕ площади (теперь это площадь поверхности цилиндра)
    def area(self):
        r = self.get_radius()
        h = self.__height
        return 2 * math.pi * r * (r + h)

    # объем
    def volume(self):
        return math.pi * self.get_radius() ** 2 * self.__height

    # перегрузка метода (условная)
    def volume_with_height(self, new_height):
        return math.pi * self.get_radius() ** 2 * new_height

    # вывод
    def print(self):
        print(f"Цилиндр: центр=({self.get_x()}, {self.get_y()}), радиус={self.get_radius()}, высота={self.__height}")




c = Cylinder(1, 2, 3, 5)

c.print()

print("Площадь поверхности:", c.area())
print("Объем:", c.volume())
print("Объем с другой высотой:", c.volume_with_height(10))


'''
Наследование — это механизм расширения класса.
private ограничивает доступ к полям.
Getter и Setter обеспечивают безопасный доступ к данным.
В Python private реализуется через __ и требует использования методов доступа через self.get_x()
'''