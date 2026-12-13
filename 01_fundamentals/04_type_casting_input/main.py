"""
Lesson 04: Type Casting and Input
"""

# Type casting means changing a value from one data type to another

# str -> int
age_text = "20"
age = int(age_text)
print(age)                       # 20
print(type(age))                 # <class 'int'>

# str -> float
price = float("99.50")
print(price)                     # 99.5

# int -> float
print(float(5))                  # 5.0

# float -> int (the decimal part is cut off, not rounded)
print(int(7.9))                  # 7

# number -> str
score = 95
print("Your score is " + str(score))   # Your score is 95

# Anything -> bool
# Empty things and zero are False, everything else is True
print(bool(0))                   # False
print(bool(1))                   # True
print(bool(""))                  # False
print(bool("hello"))             # True


# Why do we need casting?
# "5" + "5" joins the text, but 5 + 5 adds the numbers
print("5" + "5")                 # 55
print(int("5") + int("5"))       # 10


# Taking input from the user
# input() always gives us a string, even if the user types a number
name = input("What is your name? ")
print("Hello,", name)
# What is your name? Rahim
# Hello, Rahim

# So if we want to do maths, we have to convert it first
age = int(input("How old are you? "))
print("Next year you will be", age + 1)
# How old are you? 20
# Next year you will be 21

height = float(input("Your height in feet: "))
print("Your height is", height)
# Your height in feet: 5.7
# Your height is 5.7


# Small example: add two numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum =", num1 + num2)
# Enter first number: 10
# Enter second number: 25
# Sum = 35


# Be careful: int("hello") or int("5.5") will crash the program
# with a ValueError. We'll learn how to handle that in the
# error handling lesson.