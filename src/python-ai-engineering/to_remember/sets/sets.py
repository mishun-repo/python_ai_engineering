browsers = {"Firefox", "Safari", "Chrome"}
print(browsers)

## check list to set
executed = [
    "Firefox",
    "Safari",
    "Chrome",
    "Opera",
    "Safari"
]
print(set(executed))

## check adding to set
browsers.add("Edge")
print(browsers)

## check remove
browsers.remove("Chrome")
print(browsers)

## check discard to safely removing an element
browsers.discard("Vivaldi")
print(browsers)