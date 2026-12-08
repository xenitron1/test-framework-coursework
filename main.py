"""Графический интерфейс системы тестирования."""

import tkinter as tk
from tkinter import ttk

from test_data import create_tests
from testing_library import TestSystem


system = TestSystem(create_tests())
"""Объект системы тестирования для графического интерфейса."""


def fill_table(rows):
    """Заполняет таблицу переданными строками."""
    for item in table.get_children():
        table.delete(item)
    for row in rows:
        table.insert("", "end", values=row)


def run_tests():
    """Запускает тесты и показывает объекты TestResult."""
    results = system.run_all()
    rows = []
    good = 0

    for number, result in enumerate(results, start=1):
        rows.append(result.to_row(number))
        if result.status == "Успешно":
            good += 1

    fill_table(rows)
    total_label.config(text=f"Всего тестов: {len(results)}")
    good_label.config(text=f"Успешно: {good}")
    bad_label.config(text=f"Ошибок: {len(results) - good}")


root = tk.Tk()
root.title("Тестирование функций")
root.geometry("950x520")

columns = ("№", "Название", "Функция", "Вход", "Эталон", "Результат", "Статус")
table = ttk.Treeview(root, columns=columns, show="headings", height=12)

for column in columns:
    table.heading(column, text=column)
    table.column(column, width=120, anchor="center")

table.pack(fill="both", expand=True, padx=15, pady=15)

button = ttk.Button(root, text="Запустить все тесты", command=run_tests)
button.pack(pady=10)

stats = tk.Frame(root)
stats.pack(pady=5)
total_label = tk.Label(stats, text="Всего тестов: 0")
good_label = tk.Label(stats, text="Успешно: 0")
bad_label = tk.Label(stats, text="Ошибок: 0")
total_label.pack(side="left", padx=15)
good_label.pack(side="left", padx=15)
bad_label.pack(side="left", padx=15)

fill_table(system.get_test_table())
root.mainloop()
