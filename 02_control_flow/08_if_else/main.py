"""
Lesson 08: If-Else Statements
"""

age = 20

# if runs the code only when the condition is True
if age >= 18:
    print("You are an adult")   # You are an adult

# else runs when the condition is False
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")   # Odd


# elif is for checking more than two cases
marks = 75

if marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")   # Grade B
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")

# python checks from the top and stops at the first True one
# so the order matters


# and, or, not
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")   # Entry allowed

if age < 18 or not has_id:
    print("Entry denied")    # (nothing prints, condition is False)


# if inside if (nested)
if age >= 18:
    if has_id:
        print("Welcome")   # Welcome
    else:
        print("Bring your ID")


# indentation is important in python
# if marks >= 40:
# print("Pass")     -> IndentationError


# one line if-else
status = "Pass" if marks >= 40 else "Fail"
print(status)   # Pass


# small example with input
temp = int(input("Enter temperature: "))

if temp > 30:
    print("It's hot")
elif temp > 20:
    print("Nice weather")
else:
    print("It's cold")

# Enter temperature: 35
# It's hot
