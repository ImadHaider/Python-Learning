"""Conditional statements, nested if, match-case, and ternary expressions."""

# 1. Grade calculator
marks = int(input("Enter marks (0-100): "))
if not 0 <= marks <= 100:
    print("Please enter marks between 0 and 100.")
elif marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# 2. Positive number and even/odd check
number = int(input("Enter a number: "))
if number > 0:
    if number % 2 == 0:
        print("Positive and even")
    else:
        print("Positive and odd")
else:
    print("Not positive")

# 3. Driving eligibility example
age = int(input("Enter your age: "))
if age >= 18:
    print("You meet the example age requirement.")
else:
    print("You are below the example age requirement.")

# 4. Club entry example (sample rule only)
age = int(input("Enter your age: "))
has_id = input("Do you have ID? (yes/no): ").strip().lower()
if age >= 20:
    if has_id == "yes":
        print("Entry allowed in this example.")
    else:
        print("ID is required in this example.")
else:
    print("Age requirement not met.")

# 5. Ternary operator
age = int(input("Enter your age: "))
status = "adult" if age >= 18 else "minor"
print(status)

# 6. match-case calculator
first = float(input("Enter first number: "))
second = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ").strip()

match operator:
    case "+":
        result = first + second
    case "-":
        result = first - second
    case "*":
        result = first * second
    case "/" if second != 0:
        result = first / second
    case "/" :
        result = "Cannot divide by zero."
    case _:
        result = "Unsupported operator."

print("Result:", result)

# 7. Day number with match-case
day = int(input("Enter day number (1-7): "))
match day:
    case 1: print("Monday")
    case 2: print("Tuesday")
    case 3: print("Wednesday")
    case 4: print("Thursday")
    case 5: print("Friday")
    case 6: print("Saturday")
    case 7: print("Sunday")
    case _: print("Invalid day")
