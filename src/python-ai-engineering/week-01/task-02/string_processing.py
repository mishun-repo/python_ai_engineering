'''
Цель: 
    Научиться эффективно обрабатывать строки, извлекать данные и создавать нормализованные значения.

Вводные данные:
    Ты получаешь текстовые логи тестирования.

Требования:
    Создай программу, которая:
        Обрабатывает каждую строку лога.
        Извлекает дату и время.
        Извлекает уровень логирования.
        Извлекает Test ID.
        Извлекает статус теста.
        Формирует отдельную строку отчёта для каждого лога.
        Считает количество записей каждого статуса.
        Определяет общее количество ошибок.

    Дополнительные условия:
        Удали лишние пробелы из входных данных.
        Не используй регулярные выражения на этом этапе.
        Не используй сторонние библиотеки.
        Предусмотри некорректные строки.
        Создай функцию для обработки одной строки лога.

Пример вывода:
    TC-001 | PASSED  | INFO
    TC-002 | FAILED  | ERROR
    TC-003 | PASSED  | INFO
    TC-004 | SKIPPED | WARNING
    TC-005 | FAILED  | ERROR

    SUMMARY:
    Total logs: 5
    Passed: 2
    Failed: 2
    Skipped: 1
    Errors: 2
'''

logs = [
    "2026-12-08 10:15:30 INFO Test TC-001 PASSED",
    "2026-12-08 10:16:12 ERROR Test TC-002 FAILED",
    "2026-12-08 10:17:05 INFO Test TC-003 PASSED",
    "2026-12-08 10:18:44 WARNING Test TC-004 SKIPPED",
    "2026-12-08 10:19:20 ERROR Test TC-005 FAILED"
]

def process_logs(batch):
    short_status = []
    SUMMARY = {
        "Total logs:": 0,
        "Passed:": 0,
        "Failed:": 0,
        "Skipped:": 0,
        "Errors:": 0
    }

    for item in batch:
        splitted_string = item.split(" ")

        SUMMARY["Total logs:"]+=1
        if splitted_string[5] == "PASSED":
            SUMMARY["Passed:"]+=1
        elif splitted_string[5] == "FAILED":
            SUMMARY["Failed:"]+=1
        else:
            SUMMARY["Skipped:"]+=1 
            
        if splitted_string[2] == "ERROR":
            SUMMARY["Errors:"]+=1

        short_status.append(splitted_string[4] + " | " + splitted_string[5] + " | " + splitted_string[2])

    for item in short_status:
        print(item)

    print('\n')
    print('SUMMARY:')

    for key, value in SUMMARY.items():
        print(key + " " + str(value))

process_logs(logs)