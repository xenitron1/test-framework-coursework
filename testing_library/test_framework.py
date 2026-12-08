"""Класс одного теста."""


class Test:
    """Хранит данные теста и выполняет его."""

    def __init__(self, name, function, params, expected):
        """Создаёт тест."""
        self.name = name
        self.function = function
        self.params = params
        self.expected = expected
        self.result = None
        self.status = "Не выполнен"

    def run(self):
        """Запускает тест."""
        try:
            self.result = self.function(*self.params)
            if self.result == self.expected:
                self.status = "Успешно"
            else:
                self.status = "Не пройден"
        except Exception as error:
            self.result = str(error)
            self.status = "Ошибка"

        return self

    def to_row(self, number):
        """Возвращает данные для строки таблицы."""
        return (
            number,
            self.name,
            self.function.__name__,
            str(self.params),
            str(self.expected),
            "-" if self.result is None else str(self.result),
            self.status,
        )
