"""Консольный интерфейс системы тестирования для запуска через CMD."""

from testing_library import TestSystem
import tests  # Импорт регистрирует классы-наследники Test.


system = TestSystem()


def show_tests():
    """Выводит текущий список тестов в CMD."""
    print()
    print("ТЕСТОВЫЙ НАБОР")
    print("-" * 90)
    print("№ | Класс | Название | Функция | Вход | Эталон | Результат | Статус")
    print("-" * 90)

    for row in system.get_rows():
        print(
            f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | "
            f"{row[4]} | {row[5]} | {row[6]} | {row[7]}"
        )

    print("-" * 90)


def run_tests():
    """Запускает все тесты и выводит результаты в CMD."""
    results = system.run_all()

    print()
    print("РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ")
    print("-" * 90)
    print("№ | Класс | Название | Функция | Вход | Эталон | Результат | Статус")
    print("-" * 90)

    good = 0
    bad = 0

    for number, result in enumerate(results, start=1):
        print(
            f"{number} | {result.class_name} | {result.name} | "
            f"{result.function_name} | "
            f"{result.params} | {result.expected} | "
            f"{result.actual} | {result.status}"
        )

        if result.status == "Успешно":
            good += 1
        else:
            bad += 1

    print("-" * 90)
    print("Всего тестов:", len(results))
    print("Успешно:", good)
    print("Ошибок:", bad)


def main():
    """Запускает консольное меню программы."""
    while True:
        print()
        print("СИСТЕМА АВТОМАТИЗИРОВАННОГО ТЕСТИРОВАНИЯ")
        print("1 - Показать тесты")
        print("2 - Запустить все тесты")
        print("0 - Выход")

        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            show_tests()
        elif choice == "2":
            run_tests()
        elif choice == "0":
            print("Работа программы завершена.")
            break
        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()
