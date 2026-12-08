"""Классы одного теста и результата тестирования."""


class TestResult:
    """Хранит результат выполнения одного теста."""

    def __init__(self, name, function_name, params, expected, actual, status):
        """Создает объект результата."""
        self.name = name
        self.function_name = function_name
        self.params = params
        self.expected = expected
        self.actual = actual
        self.status = status

    def to_row(self, number):
        """Возвращает данные результата для строки таблицы."""
        return (
            number,
            self.name,
            self.function_name,
            str(self.params),
            str(self.expected),
            str(self.actual),
            self.status
        )


class Test:
    """Хранит данные одного теста и выполняет его."""

    def __init__(self, name, function, params, expected):
        """Создает новый тест."""
        self.name = name
        self.function = function
        self.params = params
        self.expected = expected
        self.result = None
        self.status = "Не выполнен"

    def run(self):
        """Запускает тест и возвращает объект TestResult."""
        try:
            self.result = self.function(*self.params)

            if self.result == self.expected:
                self.status = "Успешно"
            else:
                self.status = "Не пройден"

        except Exception as error:
            self.result = str(error)
            self.status = "Ошибка"

        return TestResult(
            self.name,
            self.function.__name__,
            self.params,
            self.expected,
            self.result,
            self.status
        )
