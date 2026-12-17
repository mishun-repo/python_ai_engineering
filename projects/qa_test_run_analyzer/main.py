import argparse
import json
from pathlib import Path
from analyzer import parser


def get_test_run_data(data: dict) -> dict:
    return {
        "run_id": data["run_id"],
        "project": data["project"],
        "total_tests": len(data["tests"]),
    }


def main():
    pars = argparse.ArgumentParser(description="Чтение данных из JSON-файла")
    pars.add_argument("path", type=Path, help="Путь к JSON-файлу")
    args = pars.parse_args()

    try:
        raw_data = parser.load_test_run(args.path)
        summary = get_test_run_data(raw_data)

        print(f"Run ID: {summary['run_id']}")
        print(f"Project: {summary['project']}")
        print(f"Total tests: {summary['total_tests']}")
    except FileNotFoundError:
        print(f"Ошибка: файл по пути '{args.path}' не найден.")
    except IsADirectoryError:
        print(f"Ошибка: указанный путь '{args.path}' является папкой, а не файлом.")
    except json.JSONDecodeError as e:
        print(f"Ошибка разбора JSON в файле '{args.path}': некорректный формат (строка {e.lineno}, столбец {e.colno}).")
    except (KeyError, TypeError) as e:
        print(f"Ошибка структуры данных: некорректный формат или отсутствует обязательное поле ({e}).")


if __name__ == "__main__":
    main()
