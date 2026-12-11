"""Classes, objects, inheritance, properties, and special methods."""

# 1. Basic class and objects
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Marks: {self.marks}")

student1 = Student("Imad", 20, 85)
student1.show_details()

# 2. Inheritance
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

dog = Dog()
dog.eat()
dog.bark()

# 3. Multilevel inheritance
class Vehicle:
    color = "Black"

    @staticmethod
    def start():
        print("Vehicle is starting")

    @staticmethod
    def stop():
        print("Vehicle is stopping")

class Toyota(Vehicle):
    def __init__(self, name):
        self.name = name

class Car(Toyota):
    def __init__(self, name, fuel_type):
        super().__init__(name)
        self.fuel_type = fuel_type

car = Car("Example car", "Petrol")
print(car.name, car.fuel_type, car.color)
car.start()
car.stop()

# 4. Multiple inheritance
class Father:
    def work(self):
        print("Father is working")

class Mother:
    def cook(self):
        print("Mother is cooking")

class Child(Father, Mother):
    pass

child = Child()
child.work()
child.cook()

# 5. super() and method overriding / extension
class Employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary

    def show_details(self):
        print(self.role, self.department, self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        super().__init__("Engineer", "Computer Science", 75000)
        self.name = name
        self.age = age

engineer = Engineer("Imad", 20)
engineer.show_details()
print(engineer.name, engineer.age)

# 6. Class with a property
class Marks:
    def __init__(self, math, urdu, english):
        self.math = math
        self.urdu = urdu
        self.english = english

    @property
    def percentage(self):
        return (self.math + self.urdu + self.english) / 3

student_marks = Marks(99, 87, 66)
print(f"{student_marks.percentage:.2f}%")

# 7. Operator overloading
class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, other):
        return self.price > other.price

order1 = Order("Chips", 20)
order2 = Order("Tea", 30)
print(order1 > order2)

# 8. Complex-number-like class (simple learning example)
class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __add__(self, other):
        return ComplexNumber(
            self.real + other.real,
            self.imaginary + other.imaginary,
        )

    def __sub__(self, other):
        return ComplexNumber(
            self.real - other.real,
            self.imaginary - other.imaginary,
        )

    def show(self):
        print(f"{self.real} + {self.imaginary}i")

first = ComplexNumber(7, 6)
second = ComplexNumber(10, 33)
(first - second).show()

# 9. Identity vs equality
first_list = [1, 2, 3]
second_list = [1, 2, 3]
same_reference = first_list
print(first_list == second_list)  # Same values
print(first_list is second_list)  # Different objects
print(first_list is same_reference)  # Same object
