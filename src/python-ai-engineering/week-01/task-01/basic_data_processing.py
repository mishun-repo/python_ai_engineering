'''
Цель: 
    Научиться создавать переменные, работать с типами данных и выполнять базовые вычисления.

Вводные данные: 
    Представь, что ты получил информацию о тестовом прогоне

Требования:
    Напиши программу, которая:
        Извлекает информацию о тестовом прогоне.
        Выводит идентификатор, проект, окружение и браузер.
        Рассчитывает количество выполненных тестов (Passed + Failed).
        Рассчитывает процент успешных тестов.
        Рассчитывает процент неуспешных тестов.
        Рассчитывает среднее время выполнения одного теста.
        Выводит информацию о завершённости тестового прогона.
    Дополнительные условия:
        Все вычисления должны выполняться динамически из исходного словаря.
        Нельзя вручную прописывать готовые результаты вычислений.
        Проценты должны быть округлены до двух знаков после запятой.
        Нужно предусмотреть ситуацию, когда total_tests = 0.
        Нужно проверить, что сумма Passed, Failed и Skipped совпадает с Total.
'''

test_run_true = {
    "run_id": "RUN-001",
    "project": "E-commerce",
    "environment": "Staging",
    "browser": "Chrome",
    "total_tests": 100,
    "passed": 75,
    "failed": 15,
    "skipped": 10,
    "execution_time": 125.5,
    "is_completed": True
}

test_run_false = {
    "run_id": None,
    "project": "E-commerce",
    "environment": "Staging",
    "browser": "Chrome",
    "total_tests": 0,
    "passed": 75,
    "failed": 15,
    "skipped": 10,
    "execution_time": 0,
    "is_completed": True
}

def get_test_percent(tests_done, tests_total):
    return (tests_done / tests_total) * 100

def get_executed_tests(passed, failed):
    return passed + failed

def get_avg_execution_time(tests_total, execution_time):
    return execution_time / tests_total

def check_tests_number(tests_passed, tests_failed, tests_skipped, tests_total,):
    if tests_total == 0:
        raise ValueError("Количество тестов в ране - 0!")
    elif tests_passed + tests_failed + tests_skipped != tests_total:
        raise ValueError("Количество тестов в ране не совпадает с итоговым!")
    else:
        return True

def check_exec_time(execution_time):
    if execution_time == 0 or execution_time is None:
        raise ValueError("Не правильно затрекано время!")
    else:
        return True

def check_run_id(run_id):
    if run_id is None:
        raise ValueError("ID рана отсутствует!")
    else:
        return True

def check_data_validity(run_data):
    errors = []
    checks = [
        (check_run_id, (run_data["run_id"],)),
        (check_exec_time, (run_data["execution_time"],)),
        (check_tests_number, (
            run_data["passed"], 
            run_data["failed"], 
            run_data["skipped"], 
            run_data["total_tests"])
        )
    ]

    for check, args in checks:
        try:
            check(*args)
        except ValueError as e:
            errors.append(str(e))

    return errors
        
    
def get_test_result(run_data):
    validation_errors = check_data_validity(run_data)

    if validation_errors:
        return validation_errors   
    
    test_result = {}
    test_result["Test Run:"] = run_data["run_id"]
    test_result["Project:"] = run_data["project"]
    test_result["Environment:"] = run_data["environment"]
    test_result["Browser:"] = run_data["browser"]
    test_result["Total Tests:"] = run_data["total_tests"]
    test_result["Executed Tests:"] = get_executed_tests(run_data["passed"], run_data["failed"])
    test_result["Passed:"] = get_test_percent(run_data["passed"], run_data["total_tests"])
    test_result["Failed:"] = get_test_percent(run_data["failed"], run_data["total_tests"])
    test_result["Skipped:"] = get_test_percent(run_data["skipped"], run_data["total_tests"])
    test_result["Average execution time:"] = get_avg_execution_time(run_data["total_tests"], run_data["execution_time"])
    test_result["Run completed:"] = run_data["is_completed"]
    test_result["Data validation:"] = True
    
    for key, value in test_result.items():
        print(key + " " + str(value))

get_test_result(test_run_true)