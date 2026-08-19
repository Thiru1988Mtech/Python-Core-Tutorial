"""
Mini Project — Inventory Filtering & Transformation

Same inventory domain as earlier modules, now expressed through
comprehensions where they genuinely improve readability -- and a plain
loop where they wouldn't.
"""

inventory = [
    {"item": "Widget", "qty": 120, "price": 4.50, "category": "hardware"},
    {"item": "Gadget", "qty": 15, "price": 12.00, "category": "hardware"},
    {"item": "Cable", "qty": 300, "price": 1.20, "category": "accessories"},
    {"item": "Sensor", "qty": 8, "price": 25.00, "category": "electronics"},
    {"item": "Power Bank", "qty": 45, "price": 18.00, "category": "electronics"},
]

# list comprehension: filter
low_stock = [item for item in inventory if item["qty"] < 20]

# list comprehension: transform (add computed field)
with_value = [{**item, "value": round(item["qty"] * item["price"], 2)} for item in inventory]

# dict comprehension: quick lookup table by item name
price_lookup = {item["item"]: item["price"] for item in inventory}

# set comprehension: unique categories
categories = {item["category"] for item in inventory}

# nested comprehension: category -> list of item names
by_category = {
    cat: [item["item"] for item in inventory if item["category"] == cat]
    for cat in categories
}

# generator expression: total value without building an intermediate list
total_value = sum(item["qty"] * item["price"] for item in inventory)


def restock_plan(store, threshold=20, target=50):
    """Multi-branch logic -> a regular loop, not a comprehension."""
    plan = []
    for item in store:
        if item["qty"] < threshold:
            units_needed = target - item["qty"]
            cost = round(units_needed * item["price"], 2)
            plan.append({"item": item["item"], "order_qty": units_needed, "est_cost": cost})
    return plan


if __name__ == "__main__":
    print("Low stock       :", [i["item"] for i in low_stock])
    print("With value      :", with_value[0])
    print("Price lookup    :", price_lookup)
    print("Categories      :", categories)
    print("By category     :", by_category)
    print("Total inv value : ${:.2f}".format(total_value))
    print("Restock plan    :", restock_plan(inventory))
