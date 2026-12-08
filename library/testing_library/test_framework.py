"""Декоратор, базовый тест и результат его выполнения."""


def Test(function=None, *, name=None, params=(), expected=None):
    """Помечает функцию или метод для запуска системой тестирования."""
    def mark(func):
        """Записывает настройки теста, сохраняя обычный вызов функции."""
        func.test_settings = (name or func.__name__, params, expected)
        return func

    return mark if function is None else mark(function)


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


class TestCase:
    """Базовый класс для тестов с методом test()."""

    name = "Без названия"
    function_name = "-"
    params = ()
    expected = None

    @property
    def class_name(self):
        """Возвращает имя класса теста."""
        return type(self).__name__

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
            self.class_name,
            self.name,
            self.function_name,
            self.params,
            self.expected,
            self.result,
            self.status,
        )


class FunctionTest(TestCase):
    """Запускает функцию или привязанный к объекту метод с @Test."""

    def __init__(self, function, class_name="-"):
        """Берёт настройки, заданные декоратором."""
        super().__init__()
        self.function = function
        self.function_name = function.__name__
        self.name, self.params, self.expected = function.test_settings
        self.owner_name = class_name

    @property
    def class_name(self):
        """Возвращает имя класса или прочерк для обычной функции."""
        return self.owner_name

    def test(self):
        """Вызывает отмеченную функцию с параметрами теста."""
        return self.function(*self.params)
