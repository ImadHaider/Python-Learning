"""Small beginner projects: greeting, calculator, ATM simulation, and games."""

import random
import time

# 1. Greeting based on current local hour
hour = time.localtime().tm_hour
print("Current hour:", hour)
if hour < 12:
    print("Good morning!")
elif hour < 17:
    print("Good afternoon!")
else:
    print("Good evening!")

# 2. Simple calculator
first = float(input("Enter first number: "))
second = float(input("Enter second number: "))
print("Sum:", first + second)
print("Difference:", first - second)
print("Product:", first * second)
if second != 0:
    print("Division:", first / second)
else:
    print("Division is not possible with zero.")

# 3. Simple number guessing game
secret_number = random.randint(1, 10)
guess = int(input("Guess a number from 1 to 10: "))
if guess == secret_number:
    print("Correct!")
else:
    print("Not quite. The sample number was:", secret_number)

# 4. Snake, Water, Gun
choices = ("snake", "water", "gun")

def winner(user_choice, computer_choice):
    """Return the result for one round of Snake, Water, Gun."""
    if user_choice == computer_choice:
        return "Draw"
    winning_pairs = {
        ("snake", "water"),
        ("water", "gun"),
        ("gun", "snake"),
    }
    return "You win" if (user_choice, computer_choice) in winning_pairs else "Computer wins"

user_choice = input(f"Choose {choices}: ").strip().lower()
if user_choice not in choices:
    print("Invalid choice.")
else:
    computer_choice = random.choice(choices)
    print("Computer:", computer_choice)
    print(winner(user_choice, computer_choice))
