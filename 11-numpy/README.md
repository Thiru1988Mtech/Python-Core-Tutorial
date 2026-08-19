# Module 11 — NumPy

## Topics
`ndarray`, `dtype`, `shape`, indexing, slicing, `axis`, `reshape`,
`transpose`, broadcasting, vectorization, boolean/fancy indexing,
aggregations, random, basic linear algebra.

> Don't over-invest here initially — you'll revisit NumPy properly
> during ML. This module just gets the fundamentals solid.

## Key ideas

- **`ndarray`**: NumPy's core object — a homogeneous, N-dimensional
  array. Faster and more memory-efficient than a Python list because
  every element shares one `dtype`.
- **`dtype`**: the array's element type (`int64, float64, bool`, ...).
  Mixed-type lists get upcast to a common type when converted.
- **`shape`**: a tuple describing dimensions, e.g. `(3, 4)` = 3 rows, 4
  columns. **`axis`**: which dimension an operation collapses along —
  `axis=0` is "down the rows" (per column), `axis=1` is "across the
  columns" (per row).
- **Indexing/slicing**: like lists but multi-dimensional —
  `arr[1, 2]`, `arr[:, 0]` (whole first column), `arr[1:3, :]`.
- **`reshape`/`transpose`**: change an array's shape without changing
  its data (`reshape` must preserve total element count); `transpose`
  (or `.T`) swaps axes.
- **Broadcasting**: NumPy automatically "stretches" smaller arrays to
  match a larger array's shape during arithmetic, without copying data —
  e.g. `array_2d + array_1d` adds the 1D array to every row.
- **Vectorization**: expressing operations over whole arrays
  (`arr * 2`) instead of Python `for` loops — this is *why* NumPy is
  fast (operations run in compiled C, not the Python interpreter).
- **Boolean / fancy indexing**: `arr[arr > 10]` selects elements
  matching a condition; `arr[[0, 2, 4]]` selects by a list of indices.
- **Aggregations**: `.sum() .mean() .max() .min() .std()`, each
  optionally scoped with `axis=`.
- **Random**: `np.random.default_rng(seed)` for reproducible random
  arrays.
- **Basic linear algebra**: `@` / `np.dot` for matrix multiplication,
  `np.linalg.inv`, `np.linalg.solve`.

## Run it

```bash
pip install -r ../requirements.txt
python3 examples.py
python3 mini_project.py
```
