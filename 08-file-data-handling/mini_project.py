"""
Mini Project — CSV -> Python -> Clean data -> JSON

    CSV
     |
    Python
     |
    Clean data
     |
    JSON

A miniature ETL pipeline. This shape (ingest raw tabular data, validate/
clean, emit structured JSON) generalizes directly to ETL and to
RAG document-preprocessing pipelines later.
"""
import csv
import json
from pathlib import Path

WORKDIR = Path(__file__).parent / "_scratch"
WORKDIR.mkdir(exist_ok=True)

RAW_CSV = WORKDIR / "raw_inventory.csv"
CLEAN_JSON = WORKDIR / "clean_inventory.json"


def write_sample_csv(path: Path) -> None:
    raw_rows = [
        {"item": "  Widget ", "qty": "120", "price": "4.50"},
        {"item": "Gadget", "qty": "-5", "price": "12.0"},      # invalid qty
        {"item": "", "qty": "50", "price": "3.00"},              # missing name
        {"item": "Cable", "qty": "300", "price": "oops"},         # invalid price
        {"item": "Sensor", "qty": "8", "price": "25.00"},
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "qty", "price"])
        writer.writeheader()
        writer.writerows(raw_rows)


def extract(path: Path) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def clean(raw_rows: list[dict]) -> list[dict]:
    cleaned = []
    for row in raw_rows:
        name = row["item"].strip()
        if not name:
            continue                     # drop rows with no item name

        try:
            qty = int(row["qty"])
            price = float(row["price"])
        except ValueError:
            continue                     # drop rows with bad numbers

        if qty < 0:
            continue                     # drop invalid quantities

        cleaned.append({"item": name, "qty": qty, "price": price, "value": round(qty * price, 2)})
    return cleaned


def load(clean_rows: list[dict], path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(clean_rows, f, indent=2)


if __name__ == "__main__":
    write_sample_csv(RAW_CSV)
    raw = extract(RAW_CSV)
    print(f"Extracted {len(raw)} raw rows")

    cleaned = clean(raw)
    print(f"Kept {len(cleaned)} clean rows (dropped {len(raw) - len(cleaned)})")

    load(cleaned, CLEAN_JSON)
    print(f"Wrote clean data to {CLEAN_JSON}")
    print(json.dumps(cleaned, indent=2))
