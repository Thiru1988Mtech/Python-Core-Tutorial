# Module 01 — Python Basics

## Topics
Installation & interpreter, syntax, keywords, identifiers, variables,
comments, `print()`, `input()`, `None`, booleans, type conversion, `type()`,
`id()`, mutable vs immutable, naming conventions, PEP 8.

## Key ideas

- **Interpreter**: Python runs line-by-line via CPython (the default
  interpreter). `python3 --version` confirms your install.
- **Identifiers**: names for variables/functions/classes. Rules: start with
  a letter or `_`, no spaces, case-sensitive, can't be a keyword (`import
  keyword; keyword.kwlist` lists all 35).
- **Variables**: Python is dynamically typed — a name is just a label
  pointing at an object. `x = 5` then `x = "hi"` is legal; `x`'s *type*
  changed because it now points at a different object, not because the
  int mutated.
- **`None`**: the singleton "no value" object — not `0`, not `""`, not
  `False`. Use `is None` / `is not None`, never `== None`.
- **Type conversion**: implicit (`1 + 2.0 → 3.0`) vs explicit
  (`int("5")`, `str(5)`, `float("3.14")`).
- **`type(x)`** returns the class of `x`. **`id(x)`** returns the object's
  memory address — useful for proving two names point at the *same*
  object (`x is y` compares `id`s under the hood).
- **Mutable vs immutable**: `int, float, str, tuple, bool, frozenset` are
  immutable (any "change" creates a new object); `list, dict, set,
  bytearray` are mutable (changed in place — same `id`).
- **PEP 8**: `snake_case` for variables/functions, `PascalCase` for
  classes, `UPPER_CASE` for constants, 4-space indents, ≤79–99 char lines.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
