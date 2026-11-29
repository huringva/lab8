import math


def circle_area(radius: float, precision_pi: float = math.pi) -> float:
    """
    Вычисляет площадь круга.
    precision_pi: параметр по умолчанию для точности числа Пи.
    """
    if radius < 0:
        raise ValueError("Радиус не может быть отрицательным!")  # Обработка ошибок (Задание 6)
    return precision_pi * (radius ** 2)


def rectangle_area(width: float, height: float) -> float:
    """Вычисляет площадь прямоугольника."""
    if width < 0 or height < 0:
        raise ValueError("Стороны прямоугольника должны быть положительными!")
    return width * height


def triangle_area(a: float, b: float, c: float) -> float:
    """
    Вычисляет площадь треугольника по трем сторонам (формула Герона).
    """
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("Стороны треугольника должны быть больше нуля!")

    # Проверка на существование треугольника (сумма двух сторон больше третьей)
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("Треугольник с такими сторонами не существует!")

    p = (a + b + c) / 2  # Полупериметр
    return math.sqrt(p * (p - a) * (p - b) * (p - c))