"""Простые тесты для примера работы библиотеки."""

from testing_library import Test
from functions import add, subtract, multiply, divide, is_even


def get_tests():
    """Возвращает список тестов."""
    return [
        Test("Сложение", add, (2, 3), 5),
        Test("Вычитание", subtract, (10, 4), 6),
        Test("Умножение", multiply, (5, 6), 30),
        Test("Деление", divide, (10, 2), 5.0),
        Test("Четное число", is_even, (8,), True),
        Test("Нечетное число", is_even, (7,), False),
    ]
