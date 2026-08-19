# Module 10 — Comprehensions & Expressions

## Topics
List, dictionary, set, nested comprehensions, generator expressions,
readability, when *not* to use comprehensions.

## Key ideas

- **List comprehension**: `[expr for item in iterable if condition]` —
  a compact way to build a new list from an existing iterable.
- **Dict comprehension**: `{k: v for k, v in iterable}`.
- **Set comprehension**: `{expr for item in iterable}` — dedupes
  automatically.
- **Nested comprehension**: a comprehension inside a comprehension
  (e.g. flattening a matrix) — powerful but readability drops fast past
  one level of nesting.
- **Generator expression**: `(expr for item in iterable)` — same syntax
  as a list comprehension but with `()` instead of `[]`; lazy, doesn't
  build the whole list in memory. Great for large data / one-pass
  consumption.
- **When NOT to use comprehensions**: if the expression needs multiple
  statements, side effects, exception handling, or more than ~2 nested
  `for`/`if` clauses — a regular loop is more readable than a clever
  one-liner. Optimize for the next reader, not for brevity.

```python
low_stock = [
    item for item in inventory
    if item["quantity"] < 20
]
```

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
