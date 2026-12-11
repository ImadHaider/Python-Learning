"""Python basics: variables, data types, input/output, operators, and strings."""

# 1. Variables and basic data types
name = "Imad"
age = 20
height = 5.8
complex_number = 3 + 6j
is_student = True
subjects = ["Python", "Data Science"]
coordinates = (10, 20)
unique_numbers = {1, 2, 3}
student = {"name": "Imad", "age": 20}
nothing = None

for value in (
    name, age, height, complex_number, is_student,
    subjects, coordinates, unique_numbers, student, nothing
):
    print(type(value))

# 2. Input and formatted output
user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))
city = input("Enter your city: ")
print(f"My name is {user_name}, I am {user_age}, and I live in {city}.")

# 3. Arithmetic operators
a, b = 17, 5
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** 2)
print("Negative floor division:", -7 // 2)
print("Negative modulus:", -7 % 2)

# 4. Boolean conversion
print(bool(0))       # False
print(bool(""))      # False
print(bool("hello")) # True
print(bool([0]))     # True: a non-empty list is truthy
print(bool(None))    # False

# 5. Chained comparisons
x = 7
print(1 < x < 10)
print(1 < x > 10)

# 6. Strings: indexing and slicing
word = "python"
print(word[0], word[-1])
print(word[2:5])
print(word[:3] + word[3:])
print(word[::-1])

# Strings are immutable; create a new string instead of changing an index.
new_word = "j" + word[1:]
print(new_word)

# 7. Useful string methods
text = "  imad haider  "
print(text.strip())
print(text.upper())
print(text.lower())
print(text.title())
print(text.capitalize())
print(text.replace("imad", "Imad"))
print(text.split())
print(text.count("a"))
print(text.startswith("  imad"))
print(text.find("haider"))
print("ImadHaider567".isalnum())
print("Imad".isalpha())

# 8. print() separators and line endings
print(2026, 10, 31, sep="-")
print("Loading", end="...")
print("Done")
