"""Класс системы тестирования."""


class TestSystem:
    """Управляет списком тестов."""

    def __init__(self, tests):
        """Создаёт систему с заданными тестами."""
        self.tests = tests
        self.results = []

    def run_all(self):
        """Запускает тесты и возвращает список объектов TestResult."""
        self.results = []
        for test in self.tests:
            self.results.append(test.run())
        return self.results

    def get_test_table(self):
        """Возвращает текущие данные тестов для таблицы."""
        rows = []
        for number, test in enumerate(self.tests, start=1):
            rows.append(
                (
                    number,
                    test.name,
                    test.function.__name__,
                    str(test.params),
                    str(test.expected),
                    "-" if test.result is None else str(test.result),
                    test.status,
                )
            )
        return rows
