"""For loops, while loops, range(), break, continue, and nested loops."""

# 1. Iterate over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# 2. Stop a loop with break
for fruit in fruits:
    print(fruit)
    if fruit == "banana":
        break

# 3. range() examples
for number in range(1, 11):
    print(number)

print(list(range(0, 20, 5)))
print(list(range(1, 12, 2)))
print(list(range(2, 30, 3)))

# 4. Search for a number
values = (1, 2, 3, 4, 5)
target = int(input("Enter a number to search: "))
for value in values:
    if value == target:
        print("Number found")
        break
else:
    print("Number not found")

# 5. continue: skip number 3
counter = 1
while counter <= 5:
    if counter == 3:
        counter += 1
        continue
    print(counter)
    counter += 1

# 6. Multiplication table
number = int(input("Enter a number for its table: "))
for multiplier in range(1, 11):
    print(f"{number} x {multiplier} = {number * multiplier}")

# 7. Countdown
count = 10
while count > 0:
    print(count)
    count -= 1
else:
    print("Loop completed")

# 8. Nested loops: print each character on a separate line
for fruit in fruits:
    for character in fruit:
        print(character)
    print()

# 9. Print characters on one line
for fruit in fruits:
    print(" ".join(fruit))
