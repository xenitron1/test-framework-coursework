"""Драйвер проверки отдельного проекта с подключённой библиотекой."""

from testing_library import TestSystem
from tests import get_tests


def main():
    """Запускает проверки и возвращает код завершения."""
    results = TestSystem(get_tests()).run_all()
    print("ПРОВЕРКА ПРОЕКТА МАГАЗИНА")
    for number, result in enumerate(results, start=1):
        print(f"{number}. {result.name}: {result.status}")
        print(f"   Функция: {result.function_name}; вход: {result.params}")
        print(f"   Эталон: {result.expected}; результат: {result.actual}")
    successful = sum(result.status == "Успешно" for result in results)
    print("Всего тестов:", len(results))
    print("Успешно:", successful)
    print("Ошибок:", len(results) - successful)
    return 0 if successful == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
