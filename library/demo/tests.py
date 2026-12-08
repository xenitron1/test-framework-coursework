"""Примеры тестов для математических функций."""

from functions import add, divide, is_even, multiply, subtract
from testing_library import Test, TestCase


@Test(name="Сложение", params=(2, 3), expected=5)
def check_sum(a, b):
    """Вызывает функцию сложения."""
    return add(a, b)


class MathChecks:
    """Собирает математические проверки в одном классе."""

    @Test(name="Вычитание", params=(10, 4), expected=6)
    def check_difference(self, a, b):
        """Вызывает функцию вычитания."""
        return subtract(a, b)

    @Test
    def check_division_by_zero(self):
        """Показывает, как перехватывается исключение при проверке."""
        return divide(10, 0)


class MultiplicationTest(TestCase):
    """Проверяет умножение."""

    name = "Умножение"
    function_name = "multiply"
    params = (5, 6)
    expected = 30

    def test(self):
        """Вызывает функцию умножения."""
        return multiply(*self.params)


class DivisionTest(TestCase):
    """Проверяет деление."""

    name = "Деление"
    function_name = "divide"
    params = (10, 2)
    expected = 5.0

    def test(self):
        """Вызывает функцию деления."""
        return divide(*self.params)


class EvenNumberTest(TestCase):
    """Проверяет чётное число."""

    name = "Чётное число"
    function_name = "is_even"
    params = (8,)
    expected = True

    def test(self):
        """Проверяет число."""
        return is_even(*self.params)


class OddNumberTest(TestCase):
    """Проверяет нечётное число."""

    name = "Нечётное число"
    function_name = "is_even"
    params = (7,)
    expected = False

    def test(self):
        """Проверяет число."""
        return is_even(*self.params)
