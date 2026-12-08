"""Базовый тест и результат его выполнения."""


class TestResult:
    """Хранит результат выполнения тестового класса."""

    def __init__(
        self,
        class_name,
        name,
        function_name,
        params,
        expected,
        actual,
        status,
    ):
        """Создаёт объект результата."""
        self.class_name = class_name
        self.name = name
        self.function_name = function_name
        self.params = params
        self.expected = expected
        self.actual = actual
        self.status = status

    def to_row(self, number):
        """Возвращает строку для таблицы."""
        return (
            number,
            self.class_name,
            self.name,
            self.function_name,
            str(self.params),
            str(self.expected),
            str(self.actual),
            self.status,
        )


class Test:
    """Базовый класс, от которого наследуются все тесты."""

    name = "Без названия"
    function_name = "-"
    params = ()
    expected = None

    def __init__(self):
        """Создаёт тест с начальным статусом."""
        self.result = None
        self.status = "Не выполнен"

    def test(self):
        """Выполняет проверяемое действие в классе-наследнике."""
        raise NotImplementedError("Метод test() не реализован")

    def run(self):
        """Запускает метод test и возвращает TestResult."""
        try:
            self.result = self.test()
            if self.result == self.expected:
                self.status = "Успешно"
            else:
                self.status = "Не пройден"
        except Exception as error:
            self.result = f"{type(error).__name__}: {error}"
            self.status = "Не пройден"

        return TestResult(
            self.__class__.__name__,
            self.name,
            self.function_name,
            self.params,
            self.expected,
            self.result,
            self.status,
        )


def get_test_classes():
    """Возвращает все классы, которые наследуются от Test."""
    classes = []

    def collect(parent):
        for child in parent.__subclasses__():
            classes.append(child)
            collect(child)

    collect(Test)
    return classes
