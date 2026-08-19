"""Module 08 — File & Data Handling"""
import csv
import json
import os
import shutil
import glob
from pathlib import Path

WORKDIR = Path(__file__).parent / "_scratch"
WORKDIR.mkdir(exist_ok=True)

# --------------------------------------------------------------- open/read/write + with
txt_path = WORKDIR / "notes.txt"
with open(txt_path, "w", encoding="utf-8") as f:
    f.write("line one\nline two\n")

with open(txt_path, "r", encoding="utf-8") as f:
    print(f.read())

with open(txt_path, "a", encoding="utf-8") as f:
    f.write("line three\n")

# --------------------------------------------------------------- pathlib
print(txt_path.name, txt_path.suffix, txt_path.exists(), txt_path.parent)

# --------------------------------------------------------------- os / shutil / glob
os.makedirs(WORKDIR / "backup", exist_ok=True)
shutil.copy(txt_path, WORKDIR / "backup" / "notes_copy.txt")
print(glob.glob(str(WORKDIR / "*.txt")))

# --------------------------------------------------------------- CSV
csv_path = WORKDIR / "sales.csv"
rows = [
    {"item": "Widget", "qty": 10, "price": 4.5},
    {"item": "Gadget", "qty": 3, "price": 12.0},
]
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["item", "qty", "price"])
    writer.writeheader()
    writer.writerows(rows)

with open(csv_path, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)

# --------------------------------------------------------------- JSON
json_path = WORKDIR / "sales.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(rows, f, indent=2)

with open(json_path, "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded)

# --------------------------------------------------------------- JSONL
jsonl_path = WORKDIR / "sales.jsonl"
with open(jsonl_path, "w", encoding="utf-8") as f:
    for row in rows:
        f.write(json.dumps(row) + "\n")

with open(jsonl_path, "r", encoding="utf-8") as f:
    for line in f:                     # large-file friendly: one line at a time
        print(json.loads(line))

# --------------------------------------------------------------- large-file pattern
def line_count(path):
    count = 0
    with open(path, "r", encoding="utf-8") as f:
        for _ in f:                     # never loads the whole file into memory
            count += 1
    return count

print("lines in notes.txt:", line_count(txt_path))

# cleanup (keep the repo tidy when running examples repeatedly)
shutil.rmtree(WORKDIR)
