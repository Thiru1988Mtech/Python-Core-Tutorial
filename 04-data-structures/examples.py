"""Module 04 — Data Structures"""
from collections import deque

# --------------------------------------------------------------- list
fruits = ["banana", "apple", "cherry"]
fruits.append("date")
fruits.insert(0, "avocado")
fruits.remove("banana")
print(fruits)
print(sorted(fruits))                              # new sorted list
print(sorted(fruits, key=len, reverse=True))         # sort by length, desc

# --------------------------------------------------------------- tuple
point = (10, 20)
rgb = (255, 0, 0)
# point[0] = 99   # TypeError: tuples are immutable
print(point, rgb)
x, y = point       # unpacking
print(f"x={x}, y={y}")

# --------------------------------------------------------------- set
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b, a & b, a - b, a ^ b)
a.add(10)
a.discard(1)
print(a, 10 in a)

# --------------------------------------------------------------- dict
person = {"name": "Thiru", "age": 28, "role": "researcher"}
person["email"] = "thiru@example.com"    # add key
person.update({"age": 29})                # update value
print(person.get("phone", "N/A"))          # safe lookup with default
for key, value in person.items():
    print(f"  {key}: {value}")

# --------------------------------------------------------------- nested
inventory = [
    {"item": "Widget", "qty": 120, "tags": ["hardware", "bestseller"]},
    {"item": "Gadget", "qty": 15, "tags": ["hardware"]},
]
print(inventory[0]["tags"][1])
low_stock_names = [item["item"] for item in inventory if item["qty"] < 20]
print(low_stock_names)

# --------------------------------------------------------------- deque (stack/queue)
stack = deque()
stack.append("a"); stack.append("b"); stack.append("c")
print("stack pop (LIFO):", stack.pop())      # 'c'

queue = deque()
queue.append("a"); queue.append("b"); queue.append("c")
print("queue popleft (FIFO):", queue.popleft())   # 'a'
