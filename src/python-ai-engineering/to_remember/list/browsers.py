browsers = ["Chrome", "Firefox", "Safari"]
print(browsers)

## checking change
browsers[0] = "changing to Edge"
print("after change:")
print(browsers)
print("---------------")

## checking append
browsers.append("appending Opera")
print("after append:")
print(browsers)
print("---------------")

## checking insert
browsers.insert(1, "inserting Chrome")
print("after insert:")
print(browsers)
print("---------------")

## checking extend
browsers.extend(["extend Brave", "extend Vivaldi"])
print("after extension:")
print(browsers)
print("---------------")

## checking remove
browsers.remove("Firefox")
print("after remove:")
print(browsers)
print("---------------")

#3checking pop
last_browser = browsers.pop()
print("what popped:")
print(last_browser)
print("after pop:")
print(browsers)
print("---------------")

##checking del
del browsers[0]
print("after del:")
print(browsers)
print("---------------")

##checking clear
browsers.clear()
print("after clear:")
print(browsers)