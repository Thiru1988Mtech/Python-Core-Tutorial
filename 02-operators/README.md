# Module 02 — Operators

## Topics
Arithmetic, comparison, logical, assignment (incl. augmented + walrus),
bitwise, membership (`in`/`not in`), identity (`is`/`is not`), operator
precedence.

## Key ideas

- **Arithmetic**: `+ - * / // % **`. `/` always returns `float`; `//` is
  floor division; `%` is modulo (sign follows the divisor in Python).
- **Comparison**: `== != > < >= <=` return `bool`. Chainable:
  `0 < x < 10`.
- **Logical**: `and`, `or`, `not` — short-circuit and return one of the
  *operands* (not necessarily a bool): `"" or "default"` → `"default"`.
- **Assignment**: `=`, augmented (`+= -= *= /= //= %= **= &= |= ^= >>= <<=`),
  and the walrus operator `:=` (assign inside an expression, Python 3.8+).
- **Bitwise**: `& | ^ ~ << >>` operate on the binary representation of
  integers.
- **Membership**: `in` / `not in` test containment in strings, lists,
  tuples, sets, dicts (keys).
- **Identity**: `is` / `is not` compare object identity (`id()`), not
  value — use `==` for value equality, `is` only for `None`/singletons.
- **Precedence** (high → low, abbreviated): `**` → unary `+/-/~` →
  `* / // %` → `+ -` → shifts → `&` → `^` → `|` → comparisons → `not` →
  `and` → `or`. When in doubt, use parentheses.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
