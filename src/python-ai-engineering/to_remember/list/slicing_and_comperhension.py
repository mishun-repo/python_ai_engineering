numbers = [1, 2, 3, 4, 5, 6, 7]
squares = []
d_squares = []
even_squares = []

##checking list clicing
print(numbers)
print(numbers[1:4])
print(numbers[:2])
print(numbers[3:-1])

## checking comprehension
for number in numbers:
    squares.append(number ** 2)

print(squares)

d_squares = [square ** 2 for square in squares]
print(d_squares)

even_squares = [
    even ** 2 
    for even in numbers
    if even % 2 == 0
]
print(even_squares)