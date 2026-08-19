"""Module 13 — Advanced Python"""
import time
import asyncio
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, Union, Literal, TypedDict, Protocol
from itertools import chain, groupby, product
from functools import lru_cache, partial
from collections import Counter, defaultdict, namedtuple
from contextlib import contextmanager
from concurrent.futures import ThreadPoolExecutor

# --------------------------------------------------------------- iterators
class CountUp:
    def __init__(self, limit):
        self.limit, self.n = limit, 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.n >= self.limit:
            raise StopIteration
        self.n += 1
        return self.n

print(list(CountUp(5)))

# --------------------------------------------------------------- context managers
@contextmanager
def timer(label):
    start = time.perf_counter()
    yield
    print(f"{label} took {time.perf_counter() - start:.4f}s")

with timer("sleep"):
    time.sleep(0.01)

# --------------------------------------------------------------- dataclasses
@dataclass
class Product:
    name: str
    price: float
    tags: list = field(default_factory=list)

p = Product("Widget", 4.5, tags=["hardware"])
print(p)                     # auto __repr__
print(p == Product("Widget", 4.5, tags=["hardware"]))   # auto __eq__

# --------------------------------------------------------------- type hints / typing
class OrderStatus(str, Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"

class OrderDict(TypedDict):
    item: str
    qty: int
    status: Literal["pending", "shipped", "delivered"]

def find_price(name: str) -> Optional[float]:      # same as float | None
    prices = {"Widget": 4.5}
    return prices.get(name)

def parse_qty(value: Union[int, str]) -> int:        # same as int | str
    return int(value)

class SupportsArea(Protocol):     # structural typing: "anything with .area()"
    def area(self) -> float: ...

def print_area(shape: SupportsArea):
    print(f"area = {shape.area():.2f}")

order: OrderDict = {"item": "Widget", "qty": 5, "status": OrderStatus.PENDING.value}
print(order, find_price("Widget"), parse_qty("7"))

# --------------------------------------------------------------- itertools
print(list(chain([1, 2], [3, 4])))                     # flatten iterables
grouped = {k: list(v) for k, v in groupby(sorted([1, 1, 2, 2, 3]))}
print(grouped)
print(list(product([1, 2], ["a", "b"])))                 # cartesian product

# --------------------------------------------------------------- functools
@lru_cache(maxsize=None)
def fib(n):                        # memoized recursion
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(30))

add = lambda x, y: x + y
add_ten = partial(add, 10)          # pre-fill one argument
print(add_ten(5))

# --------------------------------------------------------------- collections
print(Counter("mississippi"))
dd = defaultdict(list)
dd["a"].append(1)                   # no KeyError, auto-creates the list
print(dict(dd))
Point = namedtuple("Point", ["x", "y"])
print(Point(1, 2).x)

# --------------------------------------------------------------- concurrency: threading pool
def fetch(url):
    time.sleep(0.05)                 # simulate network I/O
    return f"fetched {url}"

with ThreadPoolExecutor(max_workers=3) as pool:
    results = list(pool.map(fetch, ["a.com", "b.com", "c.com"]))
print(results)

# --------------------------------------------------------------- asyncio
async def fetch_async(name, delay):
    await asyncio.sleep(delay)
    return f"{name} done"

async def main():
    results = await asyncio.gather(
        fetch_async("task1", 0.02),
        fetch_async("task2", 0.01),
    )
    print(results)

asyncio.run(main())
