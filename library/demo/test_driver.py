"""Простой запуск примера тестов."""

from testing_library import TestSystem
import tests  # Импорт регистрирует классы-наследники Test.


def print_results(results):
    """Выводит результаты проверок и итоговую статистику."""
    print("РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ")
    print("№ | Класс | Название | Функция | Вход | Эталон | Результат | Статус")

    for number, result in enumerate(results, start=1):
        print(" | ".join(str(value) for value in result.to_row(number)))

    successful = sum(result.status == "Успешно" for result in results)
    print("Всего тестов:", len(results))
    print("Успешно:", successful)
    print("Ошибок:", len(results) - successful)


def main():
    """Запускает набор тестов и возвращает код завершения драйвера."""
    system = TestSystem()
    results = system.run_all()
    print_results(results)
    return 0 if all(result.status == "Успешно" for result in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
