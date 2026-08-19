"""Module 10 — Comprehensions & Expressions"""

# --------------------------------------------------------------- list comprehension
squares = [x ** 2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
print(squares)
print(evens)

# --------------------------------------------------------------- dict comprehension
names = ["ana", "bob", "cy"]
name_lengths = {name: len(name) for name in names}
print(name_lengths)

# invert a dict
inverted = {v: k for k, v in name_lengths.items()}
print(inverted)

# --------------------------------------------------------------- set comprehension
words = ["apple", "Banana", "APPLE", "cherry", "banana"]
unique_lower = {w.lower() for w in words}
print(unique_lower)

# --------------------------------------------------------------- nested comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [value for row in matrix for value in row]
print(flattened)

transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print(transposed)

# --------------------------------------------------------------- generator expression
sum_of_squares = sum(x ** 2 for x in range(1_000_000))   # never builds the full list
print(sum_of_squares)

# comprehension (eager) vs generator (lazy) -- both same syntax minus brackets
eager = [x for x in range(5)]
lazy = (x for x in range(5))
print(type(eager), type(lazy))
print(list(lazy))   # consume the generator

# --------------------------------------------------------------- when NOT to comprehend
# Bad: too much logic crammed into one line, hard to read/debug
# result = [f(x) if cond(x) else g(x) for x in data if other_cond(x) for y in x if y > 0]

# Better: a normal loop when there's real branching logic
def classify(numbers):
    result = []
    for n in numbers:
        if n < 0:
            result.append("negative")
        elif n == 0:
            result.append("zero")
        else:
            result.append("positive")
    return result

print(classify([-2, 0, 5, -1, 3]))
