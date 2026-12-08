"""Первая версия системы тестирования в одном файле."""


def add(a, b):
    """Возвращает сумму."""
    return a + b


def sub(a, b):
    """Возвращает разность."""
    return a - b


def mult(a, b):
    """Возвращает произведение."""
    return a * b


def div(a, b):
    """Возвращает результат деления."""
    return a / b


def even(number):
    """Проверяет число на чётность."""
    return number % 2 == 0


tests = [
    {"name": "Сложение", "function": add, "params": (2, 3), "expected": 5},
    {"name": "Вычитание", "function": sub, "params": (10, 4), "expected": 6},
    {"name": "Умножение", "function": mult, "params": (5, 6), "expected": 30},
    {"name": "Деление", "function": div, "params": (10, 2), "expected": 5.0},
    {"name": "Чётное число", "function": even, "params": (8,), "expected": True},
    {"name": "Нечётное число", "function": even, "params": (7,), "expected": False},
]
"""Набор тестов с входными данными и эталонными результатами."""


def run_all_tests():
    """Запускает весь тестовый набор."""
    print("№ | Название | Вход | Эталон | Результат | Статус")

    for number, test in enumerate(tests, start=1):
        try:
            actual = test["function"](*test["params"])
            status = "Успешно" if actual == test["expected"] else "Не пройден"
        except Exception as error:
            actual = str(error)
            status = "Ошибка"

        print(
            f"{number} | {test['name']} | {test['params']} | "
            f"{test['expected']} | {actual} | {status}"
        )


if __name__ == "__main__":
    run_all_tests()
