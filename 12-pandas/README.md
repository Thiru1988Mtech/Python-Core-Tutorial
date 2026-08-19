# Module 12 — Pandas ⭐⭐⭐⭐⭐

## Topics
`Series`, `DataFrame`, indexing, filtering, cleaning, missing values,
`groupby`, `merge/join/concat`, sorting, duplicates, `apply`, datetime,
rolling, `shift`/lag, CSV/Excel/JSON, SQL integration.

## Key ideas

- **`Series`**: a 1D labeled array (like a dict + array hybrid).
  **`DataFrame`**: a 2D table of `Series` sharing an index — think
  "spreadsheet as a Python object".
- **Indexing/filtering**: `df["col"]`, `df.loc[label]` (label-based),
  `df.iloc[pos]` (position-based), boolean masks `df[df["qty"] < 20]`.
- **Cleaning & missing values**: `df.isna()`, `df.dropna()`,
  `df.fillna(value)`, `df.astype(...)` for type coercion.
- **`groupby`**: split-apply-combine — `df.groupby("category")["qty"].sum()`
  aggregates per group.
- **`merge/join/concat`**: `merge` = SQL-style joins on keys; `concat` =
  stack DataFrames vertically/horizontally.
- **Sorting/duplicates**: `df.sort_values("col")`,
  `df.drop_duplicates()`.
- **`apply`**: run a custom function across rows/columns when a
  built-in vectorized method doesn't exist — slower than vectorized ops,
  used sparingly.
- **Datetime**: `pd.to_datetime`, `.dt` accessor, resampling
  (`df.resample("W")`) for time-series aggregation.
- **`rolling`/`shift`**: `.rolling(window=7).mean()` for moving
  averages; `.shift(1)` to create lag features (yesterday's value as a
  column) — core building blocks for forecasting.
- **I/O**: `pd.read_csv/read_excel/read_json` and the matching
  `.to_csv/.to_excel/.to_json`; `pd.read_sql` / `df.to_sql` for
  database round-trips.
- **Large CSVs**: `pd.read_csv(path, chunksize=10_000)` to process a
  file in chunks instead of loading it all into memory.

## The pipeline this module builds toward

```
ERP API
   |
Pandas
   |
Clean
   |
Transform
   |
Analyze
   |
Report
```

This becomes the **foundation for your forecasting project** — the
`rolling`/`shift` sections above are exactly what a demand-forecasting
model consumes as input features.

## Run it

```bash
pip install -r ../requirements.txt
python3 examples.py
python3 mini_project.py
```
