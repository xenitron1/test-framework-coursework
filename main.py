"""Графический интерфейс второй версии."""

import tkinter as tk
from tkinter import ttk

from test_data import create_tests


tests = create_tests()
"""Текущий набор тестов."""


def fill_table():
    """Заполняет таблицу тестами."""
    for item in table.get_children():
        table.delete(item)

    for number, test in enumerate(tests, start=1):
        table.insert("", "end", values=test.to_row(number))


def run_tests():
    """Запускает все тесты и обновляет таблицу."""
    for test in tests:
        test.run()
    fill_table()


root = tk.Tk()
root.title("Тестирование функций")
root.geometry("900x450")

columns = ("№", "Название", "Функция", "Вход", "Эталон", "Результат", "Статус")
table = ttk.Treeview(root, columns=columns, show="headings")

for column in columns:
    table.heading(column, text=column)
    table.column(column, width=120, anchor="center")

table.pack(fill="both", expand=True, padx=15, pady=15)

button = ttk.Button(root, text="Запустить тесты", command=run_tests)
button.pack(pady=10)

fill_table()
root.mainloop()
