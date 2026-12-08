"""Система запуска тестовых классов."""

from .test_framework import get_test_classes


class TestSystem:
    """Находит классы-наследники Test и запускает их."""

    def __init__(self):
        """Создаёт объекты всех найденных тестовых классов."""
        self.test_classes = get_test_classes()
        self.tests = [test_class() for test_class in self.test_classes]
        self.results = []

    def run_all(self):
        """Запускает все найденные тесты."""
        self.results = []
        for test in self.tests:
            self.results.append(test.run())
        return self.results

    def get_rows(self):
        """Возвращает начальные данные тестов для таблицы."""
        rows = []
        for number, test in enumerate(self.tests, start=1):
            rows.append(
                (
                    number,
                    test.__class__.__name__,
                    test.name,
                    test.function_name,
                    str(test.params),
                    str(test.expected),
                    "-" if test.result is None else str(test.result),
                    test.status,
                )
            )
        return rows

    def get_class_names(self):
        """Возвращает названия найденных классов-наследников."""
        return [test_class.__name__ for test_class in self.test_classes]
