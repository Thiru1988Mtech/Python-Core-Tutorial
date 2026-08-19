# Module 06 — Functions

## Topics
Definition, parameters, return values, default/keyword arguments,
`*args`/`**kwargs`, scope & LEGB, `lambda`, `map/filter/reduce`,
closures, decorators, generators, annotations, docstrings.

## Key ideas

- **Default arguments**: `def f(x, y=10)`. **Never** use a mutable
  default (`def f(items=[])`) — it's created once and shared across
  calls. Use `None` + create fresh inside the body instead.
- **`*args`**: collects extra positional args into a tuple. **`**kwargs`**:
  collects extra keyword args into a dict.
- **Scope / LEGB**: name lookup order is **L**ocal → **E**nclosing →
  **G**lobal → **B**uilt-in. `global` and `nonlocal` let you write to an
  outer scope explicitly.
- **`lambda`**: anonymous single-expression function — `lambda x: x * 2`.
  Best for short callbacks (`key=`, `sorted`), not complex logic.
- **`map(f, iterable)`**, **`filter(f, iterable)`**, **`functools.reduce(f,
  iterable)`**: functional-style transforms; often a comprehension
  (Module 10) reads more clearly than `map`/`filter`.
- **Closures**: an inner function that "remembers" variables from its
  enclosing scope even after that scope has returned.
- **Decorators**: a function that wraps another function to add
  behavior (`@decorator` sugar for `func = decorator(func)`) — logging,
  timing, retries, auth checks.
- **Generators**: functions using `yield` — produce values lazily, one
  at a time, without holding the whole sequence in memory.
- **Annotations & docstrings**: `def f(x: int) -> int:` documents
  intended types (not enforced at runtime); triple-quoted docstrings
  document behavior for `help()`.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
