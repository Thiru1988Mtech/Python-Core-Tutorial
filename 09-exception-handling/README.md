# Module 09 — Exception Handling

## Topics
`try/except/else/finally`, built-in exceptions, `raise`, custom
exceptions, exception hierarchy, API/DB errors, logging exceptions,
retry concepts.

## Key ideas

- **`try/except/else/finally`**: `try` = risky code, `except` = handle a
  failure, `else` = runs only if `try` succeeded, `finally` = always
  runs (cleanup — closing connections/files).
- **Built-in exceptions**: `ValueError, TypeError, KeyError, IndexError,
  ZeroDivisionError, FileNotFoundError, AttributeError` — catch the
  *specific* one you expect, not a bare `except:`.
- **`raise`**: trigger an exception yourself; `raise ... from e`
  preserves the original cause for debugging.
- **Custom exceptions**: subclass `Exception` (or a more specific
  built-in) to create domain-meaningful errors, e.g.
  `class InsufficientStockError(Exception): ...`.
- **Exception hierarchy**: exceptions inherit from `BaseException` →
  `Exception` → specific types. Catching a parent class also catches its
  children — `except (ValueError, TypeError):` catches either.
- **API/DB errors**: real-world code wraps network/DB calls in `try`
  blocks and translates low-level errors into your own domain
  exceptions, so callers don't need to know about `requests` or
  `sqlite3` internals.
- **Logging exceptions**: use the `logging` module (`logging.exception`
  inside an `except` block) instead of silently swallowing errors.
- **The golden rule**: **don't simply catch every exception and hide the
  problem** — a bare `except: pass` makes bugs invisible.
- **Retry concepts**: for transient failures (network blips), retry with
  a max-attempts cap and backoff, rather than looping forever.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
