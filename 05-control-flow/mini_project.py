"""
Mini Project — Inventory Stock Status Analyzer

Rule: Stock > 100 -> High, 20-100 -> Normal, < 20 -> Low
"""

inventory = [
    {"item": "Widget", "qty": 120},
    {"item": "Gadget", "qty": 55},
    {"item": "Cable", "qty": 300},
    {"item": "Sensor", "qty": 8},
    {"item": "Battery", "qty": 20},
]


def classify_stock(qty: int) -> str:
    if qty > 100:
        return "High"
    elif qty >= 20:
        return "Normal"
    else:
        return "Low"


def analyze(store: list) -> dict:
    summary = {"High": 0, "Normal": 0, "Low": 0}
    for index, record in enumerate(store, start=1):
        status = classify_stock(record["qty"])
        summary[status] += 1
        flag = " <-- REORDER" if status == "Low" else ""
        print(f"{index}. {record['item']:<10} qty={record['qty']:<5} status={status}{flag}")
    return summary


if __name__ == "__main__":
    result = analyze(inventory)
    print("-" * 40)
    for status, count in result.items():
        print(f"{status}: {count} item(s)")
