"""Драйвер тестирования пользовательских функций."""

from test_data import create_tests
from testing_library import TestSystem


def main():
    """Запускает тесты и возвращает код завершения."""
    results = TestSystem(create_tests()).run_all()

    print("№ | Название | Функция | Вход | Эталон | Результат | Статус")
    for number, result in enumerate(results, start=1):
        print(" | ".join(str(value) for value in result.to_row(number)))

    successful = sum(result.status == "Успешно" for result in results)
    print("Всего тестов:", len(results))
    print("Успешно:", successful)
    print("Ошибок:", len(results) - successful)
    return 0 if successful == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
