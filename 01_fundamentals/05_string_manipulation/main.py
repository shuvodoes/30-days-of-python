"""
Lesson 05: String Manipulation
"""

text = "I love python"
print(text)   # I love python

# len() counts everything, spaces too
print(len(text))   # 13

# index starts from 0, not 1
print(text[0])    # I
print(text[2])    # l
print(text[-1])   # n  -> -1 means last character

# slicing [start:end], end is not included
print(text[2:6])   # love
print(text[7:])    # python
print(text[::-1])  # nohtyp evol I

# changing case
print(text.upper())   # I LOVE PYTHON
print(text.lower())   # i love python
print(text.title())   # I Love Python

# strip removes extra space from both sides
name = "   rahim   "
print(name.strip())   # rahim

# replace
print(text.replace("python", "java"))   # I love java

# find gives the index, -1 if it's not there
print(text.find("love"))    # 2
print(text.find("hate"))    # -1

# count
print(text.count("o"))   # 2

# split makes a list, join makes it a string again
words = text.split()
print(words)             # ['I', 'love', 'python']
print("-".join(words))   # I-love-python

# checking
print(text.startswith("I"))     # True
print("python" in text)         # True
print("123".isdigit())          # True

# f-string, much easier than + 
first = "Rahim"
age = 20
print(f"{first} is {age} years old")   # Rahim is 20 years old

# \n makes a new line
print("Hello\nWorld")
# Hello
# World

# strings can't be changed directly
# text[0] = "U"   -> TypeError
# so we make a new one
new_text = "U" + text[1:]
print(new_text)   # U love python