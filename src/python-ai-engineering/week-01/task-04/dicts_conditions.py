'''
Цель: 
    Научиться обрабатывать вложенные структуры данных и применять бизнес-логику.

Вводные данные:
    Список с вложенными полями

Требования:
    Напиши программу, которая анализирует тестовый прогон.

    Она должна:
        Извлекать информацию о проекте и окружении.
        Считать общее количество тестов.
        Подсчитывать Passed, Failed и Skipped.
        Определять Critical Failed tests.
        Определять, есть ли ошибки критических тестов.
        Рассчитывать общий процент успешных тестов.
        Рассчитывать суммарное время выполнения.
        Формировать общий статус тестового прогона.

    Бизнес-правила
        Статус прогона:
            BLOCKED — если есть хотя бы один Critical Failed.
            FAILED — если есть Failed, но нет Critical Failed.
            PASSED — если все тесты Passed.
            INCOMPLETE — если нет Failed, но есть Skipped.
        Для однозначности применяй именно этот порядок приоритетов. Например, наличие Critical Failed должно давать BLOCKED, даже если есть другие Skipped.

    Дополнительные условия:
        Предусмотри:
            Пустой список тестов.
            Отсутствующий ключ duration.
            Неизвестный статус.
            Неизвестный приоритет.
            Для необязательного duration используй значение по умолчанию 0, а неизвестные статусы и приоритеты считай ошибкой входных данных.

        Проверка:
            Корректная обработка вложенных словарей.
            Правильная последовательность бизнес-правил.
            Отсутствие KeyError на необязательных полях.
            Валидация данных.
            Правильность вычислений.
'''

test_run = {
    "run_id": "RUN-002",
    "project": "Payment Gateway",
    "environment": "Production",
     "tests": [
        {
            "id": "TC-001",
            "name": "Payment success",
            "priority": "Critical",
            "status": "Passed",
            "duration": 2.5
        },
        {
            "id": "TC-002",
            "name": "Payment decline",
            "priority": "Critical",
            "status": "Failed",
            "duration": 1.8
        },
        {
            "id": "TC-003",
            "name": "Refund",
            "priority": "High",
            "status": "Passed",
            "duration": 3.2
        },
        {
            "id": "TC-004",
            "name": "Payment timeout",
            "priority": "High",
            "status": "Skipped",
            "duration": 0
        },
        {
            "id": "TC-005",
            "name": "Currency conversion",
            "priority": "Medium",
            "status": "Failed",
            "duration": 4.1
        }
    ]
}

def analyze_run(data):
    print(f"Project: {data['project']}")
    print(f"Environment: {data['environment']}\n")

    try:
        # Проверяем, что ключ "tests" отсутствует или список пустой
        if not data.get("tests"):
            raise ValueError("Тестового прогона не было!")

        print(f"Test run length: {len(data['tests'])}\n")
        print(f"Status count: {count_statuses(data['tests'])}\n")
        print(f"Critical Failed tests: {get_crit_fail(data['tests'])}\n")
        print(f"Success percentage: {get_success_percentage(data['tests'])}%\n")
        print(f"Overall test duration: {get_overall_test_duration(data['tests'])}\n")
        print(f"Test run status: {get_run_status(data['tests'])}\n")
    except ValueError as ve:
        print(str(ve))
    except KeyError as ke:
        print(str(ke))
    except TypeError as te:
        print(str(te))
    except Exception as e:
        print("Не известная ошибка!")



def count_statuses(data):
    status_count = {
        "Passed:" : 0,
        "Failed:" : 0,
        "Skipped:" : 0
    }

    for item in data:
        if item["status"] == "Passed":
            status_count["Passed:"]+=1
        elif item["status"] == "Failed":
            status_count["Failed:"]+=1
        elif item["status"] == "Skipped":
            status_count["Skipped:"]+=1
        else:
            raise KeyError(f"Не известный статус! {item['id']}")

    return status_count


def get_crit_fail(data):
    return [item for item in data if item["priority"] == "Critical" and item["status"] == "Failed"]
     
def get_success_percentage(data):
    if not data:
        return 0.0
    return len([item for item in data if item["status"] == "Passed"]) / len(data) * 100

def get_overall_test_duration(data):
    duration = 0
    for item in data:
        if not isinstance(item['duration'], (int, float)) or isinstance(item['duration'], bool):
            raise TypeError(f"Не известное время! {item['id']}")
        elif item['duration'] < 0:
            raise TypeError(f"Время меньше нуля! {item['id']}")
        else: duration += item["duration"]
    return duration

## КОММЕНТАРИЙ: тут тоже ума не приложил - спрашивал решения у ии. Можно будет поруткозить проблему, так как я вижу общий корень с тем что я писал в аннотации в другом файле.
def get_run_status(data):
    if not data:
        return "INCOMPLETE"

    has_failed = False
    has_skipped = False

    for item in data:
        status = item["status"]
        if status == "Failed":
            if item["priority"] == "Critical":
                return "BLOCKED"  
            has_failed = True
        elif status == "Skipped":
            has_skipped = True

    if has_failed:
        return "FAILED"
    if has_skipped:
        return "INCOMPLETE"
    return "PASSED"
    
    
analyze_run(test_run)