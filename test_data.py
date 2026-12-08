"""Набор тестов."""

from functions import add, div, even, mult, sub
from testing_library import Test


def create_tests():
    """Возвращает список тестов."""
    return [
        Test("Сложение", add, (2, 3), 5),
        Test("Вычитание", sub, (10, 4), 6),
        Test("Умножение", mult, (5, 6), 30),
        Test("Деление", div, (10, 2), 5.0),
        Test("Чётное число", even, (8,), True),
        Test("Нечётное число", even, (7,), False),
    ]
