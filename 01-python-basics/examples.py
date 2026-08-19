"""
Module 01 — Python Basics
Run each section top to bottom; read the comments as you go.
"""

# ---------------------------------------------------------------- syntax
# Python uses indentation (not braces) to define blocks.
if True:
    print("Indentation defines this block")

# ------------------------------------------------------------ variables
name = "Thiru"          # str
age = 28                # int
height = 5.9             # float
is_learning = True       # bool
nothing_yet = None       # NoneType

print(name, age, height, is_learning, nothing_yet)

# --------------------------------------------------------------- print
print("Hello", "World", sep=", ", end="!\n")   # custom separator/ending
print(f"{name} is {age} years old")            # f-string preview (Module 03)

# --------------------------------------------------------------- input
# user_input = input("Type something: ")   # uncomment to try interactively
# print("You typed:", user_input)

# --------------------------------------------------------- type & id
print(type(name), type(age), type(height), type(is_learning), type(nothing_yet))

a = [1, 2, 3]
b = a                 # b points at the SAME list object
c = [1, 2, 3]          # c is a DIFFERENT object with equal contents
print(a is b, a is c, a == c)   # True False True
print(id(a), id(b), id(c))

# --------------------------------------------------- mutable vs immutable
s = "hello"
s2 = s
s += " world"          # creates a NEW string object; s2 is untouched
print(s, s2)

lst = [1, 2]
lst2 = lst
lst.append(3)           # mutates IN PLACE; lst2 sees the change too
print(lst, lst2)

# --------------------------------------------------------- type conversion
print(int("42"), float("3.14"), str(99), bool(0), bool("non-empty"))
print(1 + 2.0)          # implicit int -> float

# --------------------------------------------------------- naming (PEP 8)
MAX_RETRIES = 3          # constant: UPPER_CASE
user_name = "thiru"      # variable: snake_case


class EmployeeRecord:    # class: PascalCase
    pass


# --------------------------------------------------------------- comments
# Single-line comment
"""
Multi-line string used as a block comment / docstring when it's the
first statement in a module, function, or class.
"""
