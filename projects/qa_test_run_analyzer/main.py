import argparse
import json
from pathlib import Path
from analyzer import parser

def main():
    pars = argparse.ArgumentParser(description="Чтение данных из JSON-файла")
    pars.add_argument("path", help="Путь к JSON-файлу:")
    args = pars.parse_args()

    try:
        raw_data = parser.load_test_run(args.path)
        result = parser.get_test_run_data(raw_data)
        print(result)
    except FileNotFoundError:
        print(f"Ошибка: файл по пути '{args.path}' не найден.")
    except IsADirectoryError:
        print(f"Ошибка: указанный путь '{args.path}' является папкой, а не файлом.")
    except json.JSONDecodeError as e:
        print(f"Ошибка разбора JSON в файле '{args.path}': некорректный формат (строка {e.lineno}, столбец {e.colno}).")
    except KeyError as e:
        print(f"Ошибка структуры данных: в JSON отсутствует обязательное поле {e}.")

if __name__ == "__main__":
    main()