"""Module 06 — Functions"""
from functools import reduce, wraps

# ------------------------------------------------------ basics + defaults
def greet(name: str, greeting: str = "Hello") -> str:
    """Return a greeting string. Demonstrates default args + annotations."""
    return f"{greeting}, {name}!"

print(greet("Thiru"))
print(greet("Thiru", greeting="Namaste"))
print(greet(name="Thiru", greeting="Hi"))    # keyword arguments

# ------------------------------------------------------ mutable default pitfall
def bad_append(item, bucket=[]):        # DON'T do this
    bucket.append(item)
    return bucket

def good_append(item, bucket=None):      # DO this instead
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(bad_append("a"), bad_append("b"))     # ['a'] then ['a', 'b'] -- bug!
print(good_append("a"), good_append("b"))    # ['a'] then ['b'] -- correct

# ------------------------------------------------------ *args / **kwargs
def summarize_sales(*amounts, **meta):
    total = sum(amounts)
    tags = ", ".join(f"{k}={v}" for k, v in meta.items())
    return f"Total: {total} ({tags})"

print(summarize_sales(100, 200, 50, region="south", quarter="Q3"))

# ------------------------------------------------------ scope / LEGB
counter = 0                          # global

def increment():
    global counter                    # write to the global, not a local copy
    counter += 1

increment(); increment()
print("counter:", counter)

def make_counter():
    count = 0                          # enclosing scope for inner()
    def inner():
        nonlocal count
        count += 1
        return count
    return inner

c = make_counter()
print(c(), c(), c())                     # 1 2 3 -- this is also a CLOSURE

# ------------------------------------------------------ lambda / map / filter / reduce
squares = list(map(lambda x: x ** 2, range(6)))
evens = list(filter(lambda x: x % 2 == 0, range(10)))
total = reduce(lambda acc, x: acc + x, range(1, 6))   # 1+2+3+4+5
print(squares, evens, total)

# ------------------------------------------------------ decorators
def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(3, 4)

# ------------------------------------------------------ generators
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for value in countdown(3):
    print("countdown:", value)

# generators are lazy: this doesn't build a full list in memory
squares_gen = (x ** 2 for x in range(1_000_000))
print(next(squares_gen), next(squares_gen))
