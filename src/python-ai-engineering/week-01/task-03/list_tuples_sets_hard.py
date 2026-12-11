'''
Цель: 
    Научиться работать с коллекциями, фильтровать данные, удалять дубликаты и выполнять операции над множествами.

Вводные данные:
    Каждый элемент — tuple со следующими значениями:
        (test_id, test_name, priority, status).

Требования:
    Определи:
        Какие тесты входят в оба набора.
        Какие тесты есть только в Smoke.
        Какие тесты есть только в Regression.
        Сколько всего уникальных тестов.

    Проверка:
        Правильное использование List, Tuple и Set.
        Понимание неизменяемости tuple.
        Корректные операции над множествами.
        Отсутствие изменения исходных данных.
        Корректная фильтрация.
'''

smoke_tests = {
    "TC-001",
    "TC-002",
    "TC-003",
    "TC-004"
}

regression_tests = {
    "TC-002",
    "TC-003",
    "TC-005",
    "TC-006"
}

def test_multitudes(gr_1, gr_2):
    print('Tests in both groups:')
    print(gr_1 & gr_2)

    print('\n')
    print('Tests only in Smoke:')
    print(gr_1 - gr_2)

    print('\n')
    print('Tests only in Regression:')
    print(gr_2 - gr_1)

    print('\n')
    print('Only unique tests in both groups:')
    print(gr_1 ^ gr_2)

test_multitudes(smoke_tests, regression_tests)