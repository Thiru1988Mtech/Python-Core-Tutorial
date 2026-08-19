"""Module 05 — Control Flow"""

# --------------------------------------------------------------- if/elif/else
stock = 55
if stock > 100:
    status = "High"
elif stock >= 20:
    status = "Normal"
else:
    status = "Low"
print(status)

# --------------------------------------------------------------- for / while
for i in range(5):
    print("for i =", i)

n = 0
while n < 3:
    print("while n =", n)
    n += 1

# --------------------------------------------------------------- break/continue/pass
for i in range(10):
    if i == 3:
        continue      # skip 3
    if i == 7:
        break          # stop at 7
    if i == 5:
        pass            # placeholder, does nothing
    print("loop value:", i)

# --------------------------------------------------------------- nested loops
matrix = [[1, 2], [3, 4], [5, 6]]
for row in matrix:
    for value in row:
        print(value, end=" ")
print()

# --------------------------------------------------------------- conditional expression
age = 16
label = "adult" if age >= 18 else "minor"
print(label)

# --------------------------------------------------------------- enumerate
items = ["apple", "banana", "cherry"]
for index, value in enumerate(items, start=1):
    print(f"{index}: {value}")

# --------------------------------------------------------------- zip
names = ["Asha", "Ravi", "Meera"]
scores = [88, 92, 76]
for name, score in zip(names, scores):
    print(f"{name} scored {score}")

# --------------------------------------------------------------- match/case
def describe_status_code(code: int) -> str:
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500 | 502 | 503:
            return "Server Error"
        case c if c >= 400 and c < 500:
            return "Client Error"
        case _:
            return "Unknown"

for code in [200, 404, 503, 418]:
    print(code, "->", describe_status_code(code))
