# Module 05 — Control Flow

## Topics
`if/elif/else`, `for`, `while`, `break`, `continue`, `pass`, nested
loops, conditional expressions, `enumerate()`, `zip()`, `match/case`.

## Key ideas

- **`if/elif/else`**: standard branching; remember truthiness — `0, "",
  [], {}, None, False` are all falsy.
- **`for`**: iterates over any *iterable* (list, string, dict, range,
  file, generator...). **`while`**: repeats while a condition holds —
  watch for infinite loops.
- **`break`** exits the loop entirely; **`continue`** skips to the next
  iteration; **`pass`** is a no-op placeholder (e.g. an empty function
  body while stubbing code).
- **Nested loops**: a loop inside a loop — O(n·m). `break` only exits
  the *innermost* loop.
- **Conditional expression** (ternary): `value_if_true if condition else
  value_if_false` — a compact single-line `if/else`.
- **`enumerate(iterable, start=0)`**: yields `(index, value)` pairs —
  avoids manual counters.
- **`zip(*iterables)`**: pairs up multiple iterables element-wise, stops
  at the shortest.
- **`match/case`** (3.10+): structural pattern matching — a more
  powerful `switch`, can match types/shapes, not just values.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
