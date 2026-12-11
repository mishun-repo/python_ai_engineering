browsers = ["Chrome", "Firefox", "Safari"]
numbers = [5, 1, 2, 9, 6, 3]

##cheching basic search
print("Search result for Chrome in browsers: " + str("Chrome" in browsers))
print("Search index for Firefox in browsers: " + str(browsers.index("Firefox")))
print("Counting instances of Safari in browsers: " + str(browsers.count("Safari")))

##checking basic sort
sorted_numbers = sorted(numbers)
print(sorted_numbers, numbers)
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)

##checking for
for browser in browsers:
    print(browser)

##checking enumeration