"""Module 02 — Operators"""

# --------------------------------------------------------------- arithmetic
a, b = 17, 5
print(a + b, a - b, a * b, a / b, a // b, a % b, a ** b)
# 22   12   85   3.4  3    2    1419857

# --------------------------------------------------------------- comparison
print(a == b, a != b, a > b, a < b, a >= b, a <= b)
print(1 < a < 20)          # chained comparison

# --------------------------------------------------------------- logical
print(True and False, True or False, not True)
print("" or "fallback")     # short-circuit: returns "fallback"
print("set" and "value")    # short-circuit: returns "value" (last truthy)

# --------------------------------------------------------------- assignment
x = 10
x += 5    # x = x + 5
x -= 2
x *= 3
x //= 4
print(x)

# walrus operator: assign AND use in one expression
data = [1, 2, 3, 4, 5]
if (n := len(data)) > 3:
    print(f"list has {n} items, that's more than 3")

# --------------------------------------------------------------- bitwise
p, q = 12, 10          # 1100, 1010
print(p & q, p | q, p ^ q, ~p, p << 1, p >> 1)
# 8      14     6      -13    24      6

# --------------------------------------------------------------- membership
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits, "mango" not in fruits)

# --------------------------------------------------------------- identity
x1 = [1, 2]
x2 = [1, 2]
x3 = x1
print(x1 == x2, x1 is x2)   # True False (equal value, different objects)
print(x1 is x3)             # True (same object)

# --------------------------------------------------------------- precedence
result = 2 + 3 * 4 ** 2 - (5 % 2)
#         2 +   3*16   -    1   = 2 + 48 - 1 = 49
print(result)
