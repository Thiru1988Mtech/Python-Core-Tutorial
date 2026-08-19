"""
Mini Project — Sales/Inventory Numerical Analysis

Uses NumPy for vectorized computation over a week of sales for several
SKUs -- the kind of numerical core that later sits underneath a Pandas
DataFrame (Module 12).
"""
import numpy as np

items = ["Widget", "Gadget", "Cable", "Sensor"]
prices = np.array([4.50, 12.00, 1.20, 25.00])

# rows = items, columns = days (Mon..Sun)
daily_sales = np.array([
    [12, 15, 10, 18, 20, 25, 8],     # Widget
    [3, 2, 4, 1, 5, 6, 2],            # Gadget
    [40, 35, 50, 45, 60, 55, 30],       # Cable
    [1, 0, 2, 1, 1, 3, 0],               # Sensor
])

weekly_units = daily_sales.sum(axis=1)                # per item, across the week
daily_revenue = daily_sales * prices[:, None]           # broadcast price down each row
weekly_revenue = daily_revenue.sum(axis=1)
best_day_index = daily_revenue.sum(axis=0).argmax()      # which day earned the most
low_movers = np.array(items)[weekly_units < 10]           # boolean/fancy indexing


def report():
    print(f"{'Item':<10}{'Units/wk':>10}{'Revenue/wk':>14}")
    for item, units, revenue in zip(items, weekly_units, weekly_revenue):
        print(f"{item:<10}{units:>10}{revenue:>14.2f}")
    print(f"\nTotal weekly revenue: {weekly_revenue.sum():.2f}")
    print(f"Best sales day (index 0=Mon): {best_day_index}")
    print(f"Low movers (<10 units/wk): {list(low_movers)}")
    print(f"Revenue std dev across items: {weekly_revenue.std():.2f}")


if __name__ == "__main__":
    report()
