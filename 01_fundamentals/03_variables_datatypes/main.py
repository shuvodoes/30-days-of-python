"""
Lesson 03: Variables and Data Types
"""

# A variable is just a name that holds a value
name = "Rahim"
age = 20
height = 5.7
is_student = True

print("Name:", name)             # Name: Rahim
print("Age:", age)               # Age: 20
print("Height:", height)         # Height: 5.7
print("Is student:", is_student) # Is student: True

# Values can be changed anytime
age = 21
print("Updated age:", age)       # Updated age: 21


# Naming rules:
# - can't start with a number
# - only letters, numbers and underscores
# - case matters (age and Age are different)
# - can't use Python keywords like if, for, class
# We use snake_case in Python
first_name = "Karim"
total_marks = 450

# Constants are written in capital letters
PI = 3.1416


# Assigning many variables at once
a, b, c = 1, 2, 3
x = y = z = 0

print(a, b, c)                   # 1 2 3
print(x, y, z)                   # 0 0 0


# Basic data types
number = 10                      # int   (whole number)
price = 99.99                    # float (decimal number)
message = "Hello"                # str   (text)
is_active = False                # bool  (True or False)
nothing = None                   # NoneType (means "no value")

# type() tells us what kind of data a variable holds
print(type(number))              # <class 'int'>
print(type(price))               # <class 'float'>
print(type(message))             # <class 'str'>
print(type(is_active))           # <class 'bool'>
print(type(nothing))             # <class 'NoneType'>


# Quick preview of collections (we'll learn these in detail later)
fruits = ["apple", "banana", "mango"]    # list
coordinates = (23.8, 90.4)               # tuple
unique_ids = {1, 2, 3}                   # set
student = {"name": "Rahim", "age": 21}   # dict

print(type(fruits))              # <class 'list'>
print(type(coordinates))         # <class 'tuple'>
print(type(unique_ids))          # <class 'set'>
print(type(student))             # <class 'dict'>

