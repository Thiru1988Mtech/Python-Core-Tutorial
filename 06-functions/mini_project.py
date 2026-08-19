"""
Mini Project — Reusable ERP Utility Library

calculate_stock(), calculate_demand(), calculate_sales(),
calculate_reorder_point() — small, composable, well-documented
functions, exactly the shape you'd import into a larger ERP codebase.
"""
from functools import reduce


def calculate_stock(opening_stock: int, received: int, sold: int) -> int:
    """Current stock = opening + received - sold."""
    return opening_stock + received - sold


def calculate_demand(sales_history: list[int]) -> float:
    """Average demand per period from a list of past period sales."""
    if not sales_history:
        return 0.0
    return sum(sales_history) / len(sales_history)


def calculate_sales(*daily_sales: int) -> int:
    """Total sales across any number of days, via *args."""
    return reduce(lambda acc, x: acc + x, daily_sales, 0)


def calculate_reorder_point(avg_daily_demand: float, lead_time_days: int,
                             safety_stock: int = 0) -> float:
    """Reorder point = (avg demand * lead time) + safety stock."""
    return avg_daily_demand * lead_time_days + safety_stock


def stock_report(item: str, **kwargs) -> str:
    """Build a one-line report from arbitrary keyword metrics (**kwargs)."""
    metrics = ", ".join(f"{k}={v}" for k, v in kwargs.items())
    return f"[{item}] {metrics}"


if __name__ == "__main__":
    current = calculate_stock(opening_stock=200, received=50, sold=80)
    demand = calculate_demand([10, 12, 8, 15, 11])
    total_sales = calculate_sales(10, 12, 8, 15, 11)
    reorder_point = calculate_reorder_point(avg_daily_demand=demand, lead_time_days=7, safety_stock=15)

    print(stock_report(
        "Widget",
        current_stock=current,
        avg_demand=round(demand, 2),
        total_sales=total_sales,
        reorder_point=round(reorder_point, 2),
        needs_reorder=current <= reorder_point,
    ))
