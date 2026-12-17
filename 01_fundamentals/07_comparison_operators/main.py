"""
Lesson 07: Comparison Operators
"""

a = 10
b = 5

# comparison always gives True or False
print(a == b)   # False  -> is equal to
print(a != b)   # True   -> is not equal to
print(a > b)    # True
print(a < b)    # False
print(a >= 10)  # True   -> greater than or equal
print(b <= 4)   # False  -> less than or equal

# careful: = stores a value, == compares two values
x = 5       # assigning
print(x == 5)   # True    -> comparing


# works with strings too
print("apple" == "apple")    # True
print("apple" == "Apple")    # False  -> capital letters matter
print("apple" < "banana")    # True   -> compared alphabetically


# int and float can be compared
print(5 == 5.0)    # True
print("5" == 5)    # False  -> text and number are not the same


# you can chain them
age = 20
print(18 <= age <= 25)   # True
print(1 < 5 < 3)         # False


# combining with and, or, not
print(age >= 18 and age <= 60)   # True  -> both must be true
print(age < 18 or age > 60)      # False -> at least one must be true
print(not age > 18)              # False -> flips True/False


# small example with input
user_age = int(input("Enter your age: "))
print("Can vote:", user_age >= 18)
# Enter your age: 20
# Can vote: True