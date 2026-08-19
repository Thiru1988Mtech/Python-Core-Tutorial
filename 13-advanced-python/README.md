# Module 13 — Advanced Python

## Topics
Iterators, generators, decorators, closures, context managers,
dataclasses, type hints, `itertools`, `functools`, `collections`,
`contextlib`, `typing`, concurrency (`threading`, `multiprocessing`,
`concurrent.futures`, `asyncio`/`async`/`await`), type system
(`Optional`, `Union`/`|`, `Literal`, `TypedDict`, `Protocol`, `Generic`,
`Enum`).

This module ties together everything from Modules 1–12.

## Key ideas

- **Iterators**: any object with `__iter__`/`__next__`. `for` loops are
  sugar for repeatedly calling `next()` until `StopIteration`.
- **Generators/closures/decorators**: revisited from Module 06, now used
  in production-style code (logging decorators, config closures).
- **Context managers**: objects supporting `with` via `__enter__`/
  `__exit__` (or `@contextlib.contextmanager`) — guarantee setup/teardown
  even on error (files, locks, DB transactions).
- **Dataclasses**: `@dataclass` auto-generates `__init__`, `__repr__`,
  `__eq__` for simple data-holding classes — less boilerplate than
  Module 07's manual `__init__`.
- **Type hints & `typing`**: `Optional[X]` (or `X | None`), `Union[A,
  B]` (or `A | B`), `Literal["a", "b"]` for restricted string values,
  `TypedDict` for dict-shaped data, `Protocol` for structural typing
  ("duck typing" made checkable), `Generic` for reusable
  container-like classes.
- **`Enum`**: named constants grouped in a type-safe class — clearer
  than magic strings/ints.
- **`itertools`/`functools`/`collections`**: `chain, groupby, product`;
  `lru_cache, partial`; `Counter, defaultdict, namedtuple` — the
  standard library's most reused utility toolkits.
- **`contextlib`**: `@contextmanager` turns a generator function into a
  context manager without writing a full class.
- **Concurrency**:
  - `threading` — good for I/O-bound work (network/file waits); limited
    by the GIL for CPU-bound work.
  - `multiprocessing` — separate processes, true parallelism for
    CPU-bound work.
  - `concurrent.futures` — a higher-level pool API (`ThreadPoolExecutor`,
    `ProcessPoolExecutor`) over both.
  - `asyncio`/`async`/`await` — single-threaded cooperative concurrency,
    ideal for many concurrent I/O-bound tasks (API calls, DB queries).

## The bridge forward

The mini project — a layered **Production-style Python Service**
(`API → Service Layer → Data Processing → Database → Logging → Error
Handling`) — deliberately mirrors real backend architecture, and is the
bridge to **Module 14: Python Project Structure & Engineering**.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
