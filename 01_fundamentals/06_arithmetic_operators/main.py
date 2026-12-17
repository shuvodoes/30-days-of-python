"""
Lesson 06: Arithmetic Operators
"""

a = 10
b = 3

print(a + b)    # 13
print(a - b)    # 7
print(a * b)    # 30

# normal division always gives a float
print(a / b)    # 3.3333333333333335
print(10 / 2)   # 5.0  -> still float, even though it divides perfectly

# // floor division, removes the decimal part
print(a // b)   # 3

# % modulus, gives the remainder
print(a % b)    # 1
print(7 % 2)    # 1  -> if remainder is 0 the number is even, otherwise odd

# ** power
print(a ** b)   # 1000  -> 10 x 10 x 10
print(2 ** 5)   # 32


# order matters, multiplication happens before addition
print(2 + 3 * 4)     # 14
print((2 + 3) * 4)   # 20  -> brackets go first
print(10 - 2 * 3)    # 4


# shortcut operators
x = 10
x += 5     # same as x = x + 5
print(x)   # 15

x -= 3
print(x)   # 12

x *= 2
print(x)   # 24

x /= 4
print(x)   # 6.0


# round() for cleaning up decimals
print(round(a / b, 2))   # 3.33
print(round(3.14159, 2)) # 3.14


# small example with input
side = int(input("Enter side of a square: "))
print("Area is", side ** 2)
# Enter side of a square: 4
# Area is 16