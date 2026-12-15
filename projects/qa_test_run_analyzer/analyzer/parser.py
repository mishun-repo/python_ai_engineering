'''
Задача:
    Прочитать JSON-файл и вернуть содержащиеся в нём данные.

Требования к функции:
    1. Принимает путь к JSON-файлу.
    2. Открывает файл для чтения.
    3. Загружает JSON.
    4. Возвращает полученные данные.
    5. Корректно закрывает файл.
    6. Обрабатывает ситуацию, когда файл не существует.
    7. Обрабатывает ситуацию, когда JSON содержит синтаксическую ошибку.
'''

import json
from pathlib import Path

def load_test_run(file_path: Path):
    location = str(file_path)
    
    with open(location, mode="r", encoding="utf-8") as file:
        data = json.load(file)
    return data