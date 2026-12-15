import argparse
from analyzer import parser

def main():
    pars = argparse.ArgumentParser(description="Чтение данных из JSON-файла")
    pars.add_argument("path", help="Путь к JSON-файлу:")
    args = pars.parse_args()

    result = parser.load_test_run(args.path)
    print(result)

if __name__ == "__main__":
    main()