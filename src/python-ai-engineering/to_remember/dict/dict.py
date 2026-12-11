test_case = {
    "id": "TC-001",
    "summary": "Feature Opening",
    "browser": "",
    "preconditions": [
        "Feature is enabled",
        "User has valid progress on accont for feature visibility"
    ],
    "steps_expected": {
        "Open the game": "Game opened",
        "Click on feature Icon": "Feature is opened",
        "Pay attention on screen": "Feature Main Screen is opened"
    }
}

## checking retriving data
print(test_case["id"])
print(test_case.get("browser", "Chrome"))
print(test_case["preconditions"][0])

## checking deletion
del test_case["browser"]

## checking through
print(test_case.keys())
print(test_case.values())
print(test_case.items())

## checking for
for key, value in test_case.items():
    print(key, value)

## checking key existance
if "priority" in test_case:
    print(test_case["priority"])

## checking nesting dict in dict
test_case["environment"] = {
    "browser": "Chrome",
    "os": "Windows"
}
print(test_case["environment"]["browser"])

## checking dict comprehension
numbers = [1, 2, 3, 4]
squares_dict = {
    number: number ** 2
    for number in numbers
}
print(squares_dict)