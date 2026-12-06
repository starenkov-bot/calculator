"""
Модуль calc_logic.py.
Содержит математические функции для консольного калькулятора.
"""

import math


def add(a: float, b: float) -> float:
    """Складывает два числа.

    Args:
        a: Первое слагаемое.
        b: Второе слагаемое.

    Returns:
        Сумма двух чисел.
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Вычитает из первого числа второе.

    Args:
        a: Уменьшаемое.
        b: Вычитаемое.

    Returns:
        Разность двух чисел.
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Умножает два числа.

    Args:
        a: Первый множитель.
        b: Второй множитель.

    Returns:
        Произведение двух чисел.
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Делит первое число на второе.

    Args:
        a: Делимое.
        b: Делитель.

    Returns:
        Частное от деления.

    Raises:
        ValueError: Если делитель равен нулю.
    """
    if b == 0:
        raise ValueError("На ноль делить нельзя!")
    return a / b


def power(a: float, b: float) -> float:
    """Возводит число в степень.

    Args:
        a: Основание степени.
        b: Показатель степени.

    Returns:
        Результат возведения в степень.
    """
    return a ** b


def square_root(a: float) -> float:
    """Вычисляет квадратный корень числа.

    Args:
        a: Подкоренное выражение.

    Returns:
        Квадратный корень из числа a.

    Raises:
        ValueError: Если число отрицательное.
    """
    if a < 0:
        raise ValueError("Нельзя извлечь корень из отрицательного числа!")
    return math.sqrt(a)
