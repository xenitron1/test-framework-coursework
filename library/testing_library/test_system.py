"""Поиск и запуск тестов из указанного модуля."""

from inspect import getmembers, isclass, isfunction, ismethod

from .test_framework import FunctionTest, TestCase


class TestSystem:
    """Находит в модуле отмеченные тесты и тесты на основе TestCase."""

    def __init__(self, module):
        """Собирает тесты из модуля, например tests.py."""
        self.tests = []
        self.results = []
        for item in dict.fromkeys(
            item for item in vars(module).values() if isclass(item) or isfunction(item)
        ):
            if item.__module__ != module.__name__:
                continue
            if isclass(item):
                self._add_class_tests(item)
            elif hasattr(item, "test_settings"):
                self.tests.append(FunctionTest(item))

    def _add_class_tests(self, cls):
        """Добавляет отмеченные методы и обычный тест класса TestCase."""
        methods = [
            name for name, method in getmembers(cls)
            if (isfunction(method) or ismethod(method)) and hasattr(method, "test_settings")
        ]
        has_class_test = issubclass(cls, TestCase) and cls.test is not TestCase.test
        if not methods and not has_class_test:
            return

        instance = cls()
        if has_class_test and "test" not in methods:
            self.tests.append(instance)
        for name in methods:
            self.tests.append(FunctionTest(getattr(instance, name), cls.__name__))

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
                    test.class_name,
                    test.name,
                    test.function_name,
                    str(test.params),
                    str(test.expected),
                    "-" if test.status == "Не выполнен" else str(test.result),
                    test.status,
                )
            )
        return rows

    def get_class_names(self):
        """Возвращает имена классов, в которых найдены тесты."""
        return list(dict.fromkeys(test.class_name for test in self.tests if test.class_name != "-"))
