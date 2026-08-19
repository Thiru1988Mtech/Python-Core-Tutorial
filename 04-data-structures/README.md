# Module 04 — Data Structures

## Topics
List, tuple, set, dictionary, nested structures, methods, sorting,
`deque`, stack/queue concepts, choosing the right structure.

## Key ideas

- **List** `[]`: ordered, mutable, allows duplicates. Methods:
  `.append() .extend() .insert() .pop() .remove() .sort() .reverse()`.
- **Tuple** `()`: ordered, **immutable**. Use for fixed records
  (coordinates, RGB values) or as dict keys.
- **Set** `{}`/`set()`: unordered, unique elements, fast membership
  (`in`). Operations: `| (union) & (intersection) - (difference) ^
  (symmetric difference)`.
- **Dictionary** `{key: value}`: ordered (3.7+ insertion order
  guaranteed), mutable, keys must be hashable (immutable). Methods:
  `.keys() .values() .items() .get() .update() .pop() .setdefault()`.
- **Nested structures**: lists of dicts, dicts of lists — the shape most
  real-world/JSON data actually takes.
- **Sorting**: `sorted(iterable, key=..., reverse=...)` returns a new
  list; `list.sort(...)` sorts in place.
- **`collections.deque`**: double-ended queue — O(1) appends/pops from
  *both* ends (a plain list is O(n) at the front). Use it to implement a
  **stack** (`append`/`pop`, LIFO) or a **queue** (`append`/`popleft`,
  FIFO).
- **Choosing a structure**: need order + duplicates → list; need a fixed
  immutable record → tuple; need uniqueness/fast lookup → set; need
  key→value lookup → dict; need FIFO/LIFO → deque.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
