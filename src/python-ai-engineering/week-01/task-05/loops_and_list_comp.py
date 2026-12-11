'''
Цель: 
    Научиться эффективно перебирать коллекции, применять фильтрацию и создавать отчёты.

Вводные данные:
    Лист Кортежей

Требования:
    Создай аналитическую программу, которая:
        Перебирает все тестовые результаты.
        Выводит каждый тест с его статусом.
        Формирует список Passed.
        Формирует список Failed.
        Формирует список тестов, выполнение которых заняло больше трёх секунд.
        Рассчитывает среднее время выполнения.
        Находит самый долгий тест.
        Формирует список ID всех Failed-тестов.
        Считает количество тестов по статусам.
        Формирует итоговый текстовый отчёт.

Дополнительные условия:
    Обязательно используй:
        for.
        while в отдельном небольшом упражнении.
        break.
        continue.
        range().
        enumerate().
        List comprehension.
        sum(), len(), max().
    Не нужно использовать все эти конструкции в одном алгоритме. Важно продемонстрировать понимание каждой из них.

Проверка:
    Правильность статистики.
    Отсутствие ошибок при пустых коллекциях.
    Корректное использование циклов.
    Отсутствие лишних проходов по данным там, где они не нужны.
    Читаемость отчёта.
'''
test_results = [
    {"id": "TC-001", "status": "Passed", "duration": 2.1},
    {"id": "TC-002", "status": "Failed", "duration": 4.5},
    {"id": "TC-003", "status": "Passed", "duration": 1.2},
    {"id": "TC-004", "status": "Skipped", "duration": 0},
    {"id": "TC-005", "status": "Failed", "duration": 5.3},
    {"id": "TC-006", "status": "Passed", "duration": 2.8},
    {"id": "TC-007", "status": "Failed", "duration": 3.9}
]

## Так как в требованиях есть повторения (или я сам не правильно понял что эти вещи о разном)
## а именно:
## 1. Формирует список Failed.
## 2. Формирует список ID всех Failed-тестов.
## Я решил выводить обработанные данные сетами в паре id-релевантная информация (статус, время тд.)
## Так же:
## 1. Выводит каждый тест с его статусом.
## 2. Формирует итоговый текстовый отчёт.
## Пункты функционала, по существу, одинаковые
##


def analyze_test_run(data):
    print(f"All tickets: {get_statuses(data)}\n")
    print(f"Passed tickets: {get_statuses(data, "Passed")}\n")
    print(f"Failed tickets: {get_statuses(data, "Failed")}\n")
    print(f"{get_avg_duration(data)}\n")
    print(f"{get_longest(data)}\n")
    print(f"{get_longer_than_three(data)}\n")
    print(f"{count_statuses(data)}\n")
    
 
def get_avg_duration(data):
    return round(sum(item['duration'] for item in data) / len(data), 1)

def get_longest(data):
    max((item['duration'] for item in data), default=0)
    
def get_statuses(data, status=None):
    return {
        f"{item['id']} - {item['status']}"
        for item in data
        if status is None or item['status'] == status
    }

def get_longer_than_three(data):
    return {
        f"{item['id']} - {item['duration']} sec"
        for item in data
        if item['duration'] > 3
        }

def count_statuses(data):
    counts = {}
    for i in range(len(data)):
        status = data[i]["status"]
        counts[status] = counts.get(status, 0) + 1
    return counts

analyze_test_run(test_results)
