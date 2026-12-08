"""Графический интерфейс системы тестирования."""

import tkinter as tk
from tkinter import ttk

from testing_library import TestSystem
from tests import get_tests


system = TestSystem(get_tests())


def fill_table():
    """Заполняет таблицу текущим тестовым набором."""
    for item in table.get_children():
        table.delete(item)

    for row in system.get_rows():
        table.insert("", "end", values=row)


def run_tests():
    """Запускает тесты и заполняет таблицу из TestResult."""
    results = system.run_all()

    for item in table.get_children():
        table.delete(item)

    good = 0
    bad = 0

    for number, result in enumerate(results, start=1):
        table.insert("", "end", values=result.to_row(number))

        if result.status == "Успешно":
            good += 1
        else:
            bad += 1

    total_label.config(text="Всего тестов: " + str(len(results)))
    good_label.config(text="Успешно: " + str(good))
    bad_label.config(text="Ошибок: " + str(bad))


root = tk.Tk()

root.title("Тестирование функций")
root.geometry("950x520")

title = tk.Label(
    root,
    text="Система автоматизированного тестирования",
    font=("Arial", 16, "bold")
)
title.pack(pady=15)

columns = (
    "№",
    "Название",
    "Функция",
    "Входные данные",
    "Эталон",
    "Результат",
    "Статус"
)
table = ttk.Treeview(root, columns=columns, show="headings", height=12)

for col in columns:
    table.heading(col, text=col)

table.column("№", width=40, anchor="center")
table.column("Название", width=140, anchor="center")
table.column("Функция", width=100, anchor="center")
table.column("Входные данные", width=130, anchor="center")
table.column("Эталон", width=100, anchor="center")
table.column("Результат", width=120, anchor="center")
table.column("Статус", width=100, anchor="center")

table.pack(fill="both", expand=True, padx=15, pady=10)

button = ttk.Button(root, text="Запустить все тесты", command=run_tests)
button.pack(pady=10)

stats = tk.Frame(root)
stats.pack(pady=5)

total_label = tk.Label(stats, text="Всего тестов: 0", font=("Arial", 11))
total_label.pack(side="left", padx=15)

good_label = tk.Label(stats, text="Успешно: 0", font=("Arial", 11))
good_label.pack(side="left", padx=15)

bad_label = tk.Label(stats, text="Ошибок: 0", font=("Arial", 11))
bad_label.pack(side="left", padx=15)

fill_table()
root.mainloop()
