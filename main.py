"""Консольный запуск тестов из отдельных модулей."""

from test_data import create_tests


def main():
    """Запускает тесты и печатает результаты."""
    for number, test in enumerate(create_tests(), start=1):
        test.run()
        print(" | ".join(str(value) for value in test.to_row(number)))


if __name__ == "__main__":
    main()
