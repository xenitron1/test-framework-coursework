"""Тесты-классы для математических функций."""

from functions import add, divide, is_even, multiply, subtract
from testing_library import Test


class AdditionTest(Test):
    """Проверяет сложение."""

    name = "Сложение"
    function_name = "add"
    params = (2, 3)
    expected = 5

    def test(self):
        """Вызывает функцию сложения."""
        return add(*self.params)


class SubtractionTest(Test):
    """Проверяет вычитание."""

    name = "Вычитание"
    function_name = "subtract"
    params = (10, 4)
    expected = 6

    def test(self):
        """Вызывает функцию вычитания."""
        return subtract(*self.params)


class MultiplicationTest(Test):
    """Проверяет умножение."""

    name = "Умножение"
    function_name = "multiply"
    params = (5, 6)
    expected = 30

    def test(self):
        """Вызывает функцию умножения."""
        return multiply(*self.params)


class DivisionTest(Test):
    """Проверяет деление."""

    name = "Деление"
    function_name = "divide"
    params = (10, 2)
    expected = 5.0

    def test(self):
        """Вызывает функцию деления."""
        return divide(*self.params)


class EvenNumberTest(Test):
    """Проверяет чётное число."""

    name = "Чётное число"
    function_name = "is_even"
    params = (8,)
    expected = True

    def test(self):
        """Проверяет число."""
        return is_even(*self.params)


class OddNumberTest(Test):
    """Проверяет нечётное число."""

    name = "Нечётное число"
    function_name = "is_even"
    params = (7,)
    expected = False

    def test(self):
        """Проверяет число."""
        return is_even(*self.params)
