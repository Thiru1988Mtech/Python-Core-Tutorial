"""Module 12 — Pandas"""
import pandas as pd
import numpy as np

# --------------------------------------------------------------- Series / DataFrame
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s, s["b"])

df = pd.DataFrame({
    "item": ["Widget", "Gadget", "Cable", "Sensor"],
    "qty": [120, 15, 300, 8],
    "price": [4.50, 12.00, 1.20, 25.00],
    "category": ["hardware", "hardware", "accessories", "electronics"],
})
print(df)

# --------------------------------------------------------------- indexing / filtering
print(df["item"])                    # column -> Series
print(df.loc[0])                       # row by label
print(df.iloc[0:2])                     # rows by position
print(df[df["qty"] < 20])                # boolean mask filter

# --------------------------------------------------------------- cleaning / missing values
messy = pd.DataFrame({"item": ["A", "B", None], "qty": [10, None, 5]})
print(messy.isna())
print(messy.dropna())
print(messy.fillna({"item": "Unknown", "qty": 0}))

# --------------------------------------------------------------- groupby
grouped = df.groupby("category")["qty"].sum()
print(grouped)
print(df.groupby("category").agg(total_qty=("qty", "sum"), avg_price=("price", "mean")))

# --------------------------------------------------------------- merge / concat
categories_meta = pd.DataFrame({
    "category": ["hardware", "accessories", "electronics"],
    "tax_rate": [0.18, 0.12, 0.18],
})
merged = df.merge(categories_meta, on="category", how="left")
print(merged)

more_items = pd.DataFrame({"item": ["Battery"], "qty": [50], "price": [3.0], "category": ["hardware"]})
print(pd.concat([df, more_items], ignore_index=True))

# --------------------------------------------------------------- sorting / duplicates
print(df.sort_values("qty", ascending=False))
dup_df = pd.concat([df, df.iloc[[0]]], ignore_index=True)
print(dup_df.drop_duplicates())

# --------------------------------------------------------------- apply
df["value"] = df.apply(lambda row: row["qty"] * row["price"], axis=1)
print(df)

# --------------------------------------------------------------- datetime / rolling / shift
dates = pd.date_range("2026-08-01", periods=10, freq="D")
sales = pd.DataFrame({"date": dates, "units": [10, 12, 8, 15, 11, 9, 14, 16, 13, 12]})
sales["rolling_3d_avg"] = sales["units"].rolling(window=3).mean()
sales["prev_day_units"] = sales["units"].shift(1)      # lag feature
print(sales)

# --------------------------------------------------------------- I/O (round trip in memory)
csv_text = df.to_csv(index=False)
print(csv_text[:120], "...")
df_back = pd.read_csv(pd.io.common.StringIO(csv_text))
print(df_back.dtypes)
