"""Functions, arguments, lambda, map(), filter(), and reduce()."""

from functools import reduce

# 1. Basic functions
def greet(name):
    print(f"Hello, {name}!")

greet("Imad")

def add(a, b):
    return a + b

print(add(4, 5))
print(add(b=3, a=2))  # Keyword arguments

# 2. Default argument
def greet_user(name="World"):
    print(f"Hello, {name}!")

greet_user()
greet_user("Imad")

# 3. Variable number of positional arguments
def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3, 4))
print(total(10, 20))
print(total())

# 4. Variable number of keyword arguments
def show_info(**data):
    for key, value in data.items():
        print(f"{key}: {value}")

show_info(name="Imad", age=20)

# 5. Fahrenheit to Celsius
def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

for temperature in (77, 95, 50):
    print(fahrenheit_to_celsius(temperature))

# 6. Even-number function
def is_even(number):
    return number % 2 == 0

print(is_even(8))

# 7. Lambda functions
square = lambda x: x * x
product = lambda a, b: a * b
cube = lambda x: x ** 3
print(square(4), product(6, 6), cube(4))

# 8. map(): transform every item
numbers = [1, 2, 3, 4, 5]
print(list(map(lambda x: x * 2, numbers)))
print(list(map(lambda x: x ** 2, numbers)))
names = ["imad", "ali", "ahmed"]
print(list(map(str.capitalize, names)))

# 9. filter(): keep items that pass a condition
numbers = list(range(1, 11))
print(list(filter(lambda x: x % 2 == 0, numbers)))
print(list(filter(lambda x: x > 5, numbers)))

# 10. reduce(): combine items into one result
values = [10, 20, 30, 40]
print(reduce(lambda x, y: x + y, values))
print(reduce(lambda x, y: x * y, [5, 2, 3]))
