"""
Mini Project — Inventory Data Manager

Uses list-of-dicts as the core store (the shape you'll later load
straight into Pandas in Module 12), plus set/dict tricks for reporting.
"""

inventory = [
    {"sku": "W-100", "item": "Widget", "qty": 120, "price": 4.50, "category": "hardware"},
    {"sku": "G-200", "item": "Gadget", "qty": 15, "price": 12.00, "category": "hardware"},
    {"sku": "C-300", "item": "Cable", "qty": 300, "price": 1.20, "category": "accessories"},
    {"sku": "S-400", "item": "Sensor", "qty": 8, "price": 25.00, "category": "electronics"},
]


def add_item(store: list, sku: str, item: str, qty: int, price: float, category: str) -> None:
    store.append({"sku": sku, "item": item, "qty": qty, "price": price, "category": category})


def update_quantity(store: list, sku: str, delta: int) -> None:
    for record in store:
        if record["sku"] == sku:
            record["qty"] += delta
            return
    raise KeyError(f"SKU not found: {sku}")


def find_low_stock(store: list, threshold: int = 20) -> list:
    return [r for r in store if r["qty"] < threshold]


def total_inventory_value(store: list) -> float:
    return sum(r["qty"] * r["price"] for r in store)


def categories(store: list) -> set:
    return {r["category"] for r in store}          # set comprehension


def group_by_category(store: list) -> dict:
    grouped = {}
    for r in store:
        grouped.setdefault(r["category"], []).append(r["item"])
    return grouped


if __name__ == "__main__":
    add_item(inventory, "P-500", "Power Bank", 45, 18.00, "electronics")
    update_quantity(inventory, "G-200", -3)

    print("Low stock (<20):", [r["item"] for r in find_low_stock(inventory)])
    print("Total value    : ${:.2f}".format(total_inventory_value(inventory)))
    print("Categories     :", categories(inventory))
    print("Grouped        :", group_by_category(inventory))
