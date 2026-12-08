"""Тестируемые функции."""


def add(a, b):
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a, b):
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a, b):
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a, b):
    """Возвращает результат деления."""
    if b == 0:
        raise ZeroDivisionError("Деление на ноль")
    return a / b


def is_even(a):
    """Проверяет число на четность."""
    return a % 2 == 0
