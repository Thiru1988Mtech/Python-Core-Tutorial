"""
Mini Project — ERP Sales & Inventory Analysis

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

This is the foundation for a later forecasting project: note the
rolling average and lag ("shift") features at the bottom, which are
exactly the kind of input a forecasting model needs.
"""
import pandas as pd
import numpy as np

# ---- "ERP API" (simulated raw data, deliberately a bit messy) --------
raw_sales = pd.DataFrame({
    "date": pd.date_range("2026-08-01", periods=14, freq="D").tolist() * 1,
    "item": ["Widget"] * 14,
    "units_sold": [12, 15, None, 18, 20, 25, 8, 14, 16, 13, 19, 22, None, 17],
    "unit_price": [4.5] * 14,
})
raw_sales_gadget = pd.DataFrame({
    "date": pd.date_range("2026-08-01", periods=14, freq="D"),
    "item": ["Gadget"] * 14,
    "units_sold": [3, 2, 4, 1, 5, 6, 2, 3, 4, 2, 3, 5, 4, 3],
    "unit_price": [12.0] * 14,
})
raw = pd.concat([raw_sales, raw_sales_gadget], ignore_index=True)

# ---- Clean -------------------------------------------------------------
clean = raw.copy()
clean["units_sold"] = clean["units_sold"].fillna(clean.groupby("item")["units_sold"].transform("mean"))
clean["units_sold"] = clean["units_sold"].round().astype(int)
clean = clean.drop_duplicates()

# ---- Transform -----------------------------------------------------------
clean["revenue"] = clean["units_sold"] * clean["unit_price"]
clean = clean.sort_values(["item", "date"])
clean["rolling_3d_avg_units"] = (
    clean.groupby("item")["units_sold"].transform(lambda s: s.rolling(3).mean())
)
clean["prev_day_units"] = clean.groupby("item")["units_sold"].shift(1)

# ---- Analyze --------------------------------------------------------------
summary = clean.groupby("item").agg(
    total_units=("units_sold", "sum"),
    total_revenue=("revenue", "sum"),
    avg_daily_units=("units_sold", "mean"),
).round(2)

weekly = (
    clean.set_index("date")
    .groupby("item")
    .resample("W")["revenue"]
    .sum()
    .reset_index()
)

# ---- Report ----------------------------------------------------------------
def report():
    print("=== Item summary ===")
    print(summary)
    print("\n=== Weekly revenue ===")
    print(weekly)
    print("\n=== Sample rows with rolling avg / lag feature ===")
    print(clean[clean["item"] == "Widget"].head(8).to_string(index=False))


if __name__ == "__main__":
    report()
