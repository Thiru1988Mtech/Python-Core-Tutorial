"""Module 11 — NumPy"""
import numpy as np

# --------------------------------------------------------------- ndarray / dtype / shape
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr, arr.dtype, arr.shape, arr.ndim)

floats = np.array([1, 2, 3], dtype=np.float64)
print(floats.dtype)

# --------------------------------------------------------------- indexing / slicing
print(arr[0, 1])          # row 0, col 1 -> 2
print(arr[:, 0])           # whole first column -> [1, 4]
print(arr[1, :])            # whole second row -> [4, 5, 6]
print(arr[:, 1:])            # all rows, columns from index 1 -> [[2,3],[5,6]]

# --------------------------------------------------------------- axis
print(arr.sum(axis=0))     # sum down each column -> [5, 7, 9]
print(arr.sum(axis=1))      # sum across each row -> [6, 15]

# --------------------------------------------------------------- reshape / transpose
flat = np.arange(12)
reshaped = flat.reshape(3, 4)
print(reshaped)
print(reshaped.T)            # transpose -> shape (4, 3)

# --------------------------------------------------------------- broadcasting
row_totals = arr + np.array([10, 20, 30])     # (2,3) + (3,) broadcasts over rows
print(row_totals)

# --------------------------------------------------------------- vectorization
prices = np.array([4.5, 12.0, 1.2, 25.0])
qty = np.array([10, 3, 300, 8])
values = prices * qty                    # element-wise, no Python loop
print(values, values.sum())

# --------------------------------------------------------------- boolean / fancy indexing
print(values[values > 50])            # boolean indexing
print(prices[[0, 3]])                  # fancy indexing: pick specific indices
prices_copy = prices.copy()
prices_copy[prices_copy < 5] = 0        # conditional assignment
print(prices_copy)

# --------------------------------------------------------------- aggregations
print(values.mean(), values.max(), values.min(), values.std())

# --------------------------------------------------------------- random
rng = np.random.default_rng(seed=42)      # reproducible
random_ints = rng.integers(low=0, high=100, size=5)
print(random_ints)

# --------------------------------------------------------------- basic linear algebra
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(a @ b)                 # matrix multiplication
print(np.linalg.inv(a))       # matrix inverse
