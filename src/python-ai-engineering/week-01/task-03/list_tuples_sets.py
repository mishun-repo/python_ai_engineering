'''
Цель: 
    Научиться работать с коллекциями, фильтровать данные, удалять дубликаты и выполнять операции над множествами.

Вводные данные:
    Каждый элемент — tuple со следующими значениями:
        (test_id, test_name, priority, status).

Требования:
    Реализуй программу, которая:
        Выводит все тест-кейсы.
        Находит все Failed-тесты.
        Находит все Critical-тесты.
        Получает уникальные названия тестов.
        Получает уникальные статусы.
        Подсчитывает количество тестов каждого приоритета.
        Находит тест-кейсы, у которых одинаковое название.
        Создаёт новый список, содержащий только Passed-тесты.

    Дополнительные условия:
        Исходный список нельзя изменять.
        Используй set для уникальных значений.
        Используй list comprehension минимум один раз.
        Используй enumerate() минимум один раз.
        Не используй сторонние библиотеки.
'''

test_cases = [
    ("TC-001", "Login test", "High", "Passed"),
    ("TC-002", "Registration test", "Medium", "Failed"),
    ("TC-003", "Payment test", "Critical", "Failed"),
    ("TC-004", "Search test", "Low", "Passed"),
    ("TC-005", "Logout test", "Medium", "Skipped"),
    ("TC-006", "Login test", "High", "Passed"),
    ("TC-007", "Payment test", "Critical", "Failed")
]

## КОММЕНТАРИЙ: Пожалуйста объясни формулировку [item for item in data if item[3] == "Failed"], так как мне её подсказали.
## КОММЕНТАРИЙ: Для меня не ясно почему item встречается дважды - перед и после for.

def deserealize_cases(data):
    cases = set()
    failed_cases = [item for item in data if item[3] == "Failed"]
    critical_cases = [item for item in data if item[2] == "Critical"]
    passed_cases = [item for item in data if item[3] == "Passed"]
    unique_test_names = set()
    unique_statuses = set()
    priorities_count = {
        "Critical:" : 0,
        "High:" : 0,
        "Medium:" : 0,
        "Low:" : 0
    }
    grouped_by_name = {}

    for item in data:
        cases.add(item)
        unique_test_names.add(item[1])
        unique_statuses.add(item[3])

        if item[2] == "Critical":
            priorities_count["Critical:"]+=1
        elif item[2] == "High":
            priorities_count["High:"]+=1
        elif item[2] == "Medium":
            priorities_count["Medium:"]+=1
        else:
            priorities_count["Low:"]+=1

    for item in data:
        test_id, test_name = item[0], item[1]
        if test_name not in grouped_by_name:
            grouped_by_name[test_name] = []
        grouped_by_name[test_name].append(test_id)

    print('All cases:')
    for item in cases:
        print(item)

    print('\n')
    print('Failed cases:')
    for item in failed_cases:
        print(item)

    print('\n')
    print('Critical cases:')
    for item in critical_cases:
        print(item)

    print('\n')
    print('Unique test names:')
    for index, item in enumerate(unique_test_names, start = 1):
        print(str(index) + " - " + item)

    print('\n')
    print('Unique statuses:')
    for index, item in enumerate(unique_statuses, start = 1):
        print(str(index) + " - " + item)

    print('\n')
    print('Priorities_count:')
    for key, value in priorities_count.items():
        print(key + " " + str(value))

    print('\n')
    print('Cases with same name:')
    for test_name, ids in grouped_by_name.items():
        if len(ids) > 1:
            print(f"{' - '.join(ids)} - {test_name}")

    print('\n')
    print('Passed cases:')
    for index, item in enumerate(passed_cases, start = 1):
        print(str(index) + " - " + item[0])

deserealize_cases(test_cases)