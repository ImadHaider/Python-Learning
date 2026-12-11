"""File handling, exceptions, custom exceptions, and basic os operations."""

from pathlib import Path
import os

# 1. Safe file writing and reading
sample_path = Path("sample_notes.txt")
sample_path.write_text("First line\nSecond line\nThird line\n", encoding="utf-8")

with sample_path.open("r", encoding="utf-8") as file:
    print(file.read())

# 2. Read lines and process comma-separated marks
marks_path = Path("student_marks.txt")
marks_path.write_text("80,75,90\n65,70,72\n", encoding="utf-8")

with marks_path.open("r", encoding="utf-8") as file:
    for student_number, line in enumerate(file, start=1):
        math_mark, english_mark, urdu_mark = map(int, line.strip().split(","))
        print(f"Student {student_number}:")
        print("Math:", math_mark)
        print("English:", english_mark)
        print("Urdu:", urdu_mark)

# 3. File cursor: tell() and seek()
with sample_path.open("r", encoding="utf-8") as file:
    print("Initial position:", file.tell())
    print("First five characters:", file.read(5))
    print("New position:", file.tell())
    file.seek(0)
    print("From beginning:", file.readline().strip())

# 4. truncate() example
with sample_path.open("w", encoding="utf-8") as file:
    file.write("Fine, this is a file example.")
    file.truncate(4)

with sample_path.open("r", encoding="utf-8") as file:
    print(file.read())  # Fine

# 5. Exception handling
try:
    divisor = int(input("Enter a divisor: "))
    result = 10 / divisor
except ZeroDivisionError:
    print("You cannot divide by zero.")
except ValueError:
    print("Please enter a valid integer.")
else:
    print("Result:", result)
finally:
    print("Program finished.")

# 6. Custom exception
class AgeError(Exception):
    """Raised when an entered age is outside the accepted range."""

try:
    age = int(input("Enter age: "))
    if not 0 <= age <= 120:
        raise AgeError("Age must be between 0 and 120.")
    print("Age:", age)
except ValueError:
    print("Please enter a whole number.")
except AgeError as error:
    print("Age error:", error)

# 7. Custom insufficient-balance example (uses sample balance only)
class InsufficientBalanceError(Exception):
    pass

balance = 10000

def withdraw(amount):
    if amount <= 0:
        raise ValueError("Amount must be positive.")
    if amount > balance:
        raise InsufficientBalanceError("Not enough sample balance.")
    print("Withdrawal accepted in this demonstration.")

# 8. Basic operating-system information
print("Current folder:", os.getcwd())
print("Files and folders:", os.listdir())
print("Does sample_notes.txt exist?", os.path.exists(sample_path))
