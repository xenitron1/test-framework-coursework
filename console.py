"""Консольный интерфейс системы тестирования."""

from test_data import create_tests
from testing_library import TestSystem


system = TestSystem(create_tests())
"""Объект системы тестирования для консоли."""


def show_tests():
    """Показывает таблицу тестов."""
    print("№ | Название | Функция | Вход | Эталон | Результат | Статус")
    for row in system.get_test_table():
        print(" | ".join(str(value) for value in row))


def run_tests():
    """Запускает тесты и выводит список результатов."""
    results = system.run_all()
    for number, result in enumerate(results, start=1):
        print(" | ".join(str(value) for value in result.to_row(number)))

    successful = sum(result.status == "Успешно" for result in results)
    print("Всего тестов:", len(results))
    print("Успешно:", successful)
    print("Ошибок:", len(results) - successful)


def main():
    """Запускает консольное меню."""
    while True:
        print("\n1 - Показать тесты")
        print("2 - Запустить тесты")
        print("0 - Выход")
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            show_tests()
        elif choice == "2":
            run_tests()
        elif choice == "0":
            break
        else:
            print("Неверный пункт меню")


if __name__ == "__main__":
    main()
