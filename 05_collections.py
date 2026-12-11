"""Practice with lists, tuples, sets, and dictionaries."""

# 1. Lists
names = ["Imad", "Haider", "Ittehad", "Mohsin"]
names.append("Muhib")
names.insert(1, "Awais")
names.extend(["Sufyan", "Raheel"])
print(names)

names.remove("Muhib")
removed_name = names.pop()
print(names, "Removed:", removed_name)
print("Length:", len(names))
print("Count:", names.count("Imad"))
print("Index:", names.index("Mohsin"))

numbers = [3, 2, 1, 6, 7]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)
numbers.reverse()
print(numbers)

# append() adds one object; extend() adds each element from an iterable.
a = [1, 2]
a.append([3, 4])
print(a)  # [1, 2, [3, 4]]

b = [1, 2]
b.extend([3, 4])
print(b)  # [1, 2, 3, 4]

# List comprehension
squares = [number ** 2 for number in range(1, 6)]
print(squares)

# 2. Tuples
coordinates = (10, 20)
person = ("Alice", 25, "Engineer")
name, age, profession = person
print(name, age, profession)
print(coordinates[0])
print(person.count("Alice"))

numbers_tuple = (1, 2, 3, 4, 5)
first, *middle, last = numbers_tuple
print(first, middle, last)
print(type(("apple",)))
print(type(("apple")))

# 3. Sets: unique values, unordered collection
colors = {"red", "green"}
colors.add("blue")
colors.update(["yellow", "orange"])
colors.discard("purple")  # No error if item is absent
colors.remove("green")
print(colors)

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print(set_a | set_b)  # Union
print(set_a & set_b)  # Intersection
print(set_a - set_b)  # Difference
print(set_a ^ set_b)  # Symmetric difference

# 4. Dictionaries: key-value pairs
user = {
    "name": "Imad",
    "age": 20,
    "skills": ["Python", "Pandas"],
}
user["city"] = "Swat"
user["age"] = 21
print(user)
print(user.get("country"))  # None when key is absent

if "name" in user:
    print("Name key exists")

for key in user.keys():
    print(key)
for value in user.values():
    print(value)
for key, value in user.items():
    print(f"{key}: {value}")

user.pop("age")
print(user)
