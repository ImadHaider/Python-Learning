"""Beginner recursion examples. Recursion means a function calls itself."""

def countdown(number):
    if number <= 0:  # Base case
        print("Done")
        return
    print(number)
    countdown(number - 1)

def factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if number in (0, 1):
        return 1
    return number * factorial(number - 1)

def sum_to_n(number):
    if number <= 0:
        return 0
    return number + sum_to_n(number - 1)

def count_digits(number):
    number = abs(number)
    if number < 10:
        return 1
    return 1 + count_digits(number // 10)

def power(base, exponent):
    if exponent < 0:
        return 1 / power(base, -exponent)
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)

def reverse_text(text):
    if len(text) == 0:
        return text
    return reverse_text(text[1:]) + text[0]

def fibonacci(number):
    if number < 0:
        raise ValueError("Enter a non-negative integer.")
    if number in (0, 1):
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)

def sum_digits(number):
    number = abs(number)
    if number == 0:
        return 0
    return number % 10 + sum_digits(number // 10)

countdown(5)
print("Factorial:", factorial(5))
print("Sum to n:", sum_to_n(6))
print("Digits:", count_digits(204))
print("Power:", power(4, 3))
print("Reverse:", reverse_text("hello"))
print("Fibonacci:", fibonacci(8))
print("Sum of digits:", sum_digits(1234567))
