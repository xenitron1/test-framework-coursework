"""Драйвер проверки отдельного проекта с подключённой библиотекой."""

from testing_library import TestSystem
import tests  # Импорт регистрирует классы-наследники Test.


def main():
    """Запускает проверки и возвращает код завершения."""
    system = TestSystem()
    results = system.run_all()
    print("ПРОВЕРКА ПРОЕКТА МАГАЗИНА")
    print("Найденные классы:", ", ".join(system.get_class_names()))
    for number, result in enumerate(results, start=1):
        print(
            f"{number}. {result.class_name} — "
            f"{result.name}: {result.status}"
        )
        print(f"   Функция: {result.function_name}; вход: {result.params}")
        print(f"   Эталон: {result.expected}; результат: {result.actual}")
    successful = sum(result.status == "Успешно" for result in results)
    print("Всего тестов:", len(results))
    print("Успешно:", successful)
    print("Ошибок:", len(results) - successful)
    return 0 if successful == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
