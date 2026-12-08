# Курсовая по Python

Это моя курсовая про тестирование функций. В `library` лежит библиотека
и пример с математикой. В `shop_project` — отдельный пример с магазином.

Запуск в Windows из папки проекта:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install ./library
.\.venv\Scripts\python.exe library/demo/gui.py
.\.venv\Scripts\python.exe shop_project/test_driver.py
```

Для запуска из VS Code выбираю интерпретатор `.venv\Scripts\python.exe`.
В примере с математикой специально есть деление на ноль, чтобы в окне
было видно, как выглядит непройденный тест.
