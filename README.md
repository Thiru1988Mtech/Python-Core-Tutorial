# Python Core — Modules 01–13

A hands-on, sequential Python curriculum: syntax → data structures → OOP →
file/data handling → NumPy/Pandas → advanced Python. Each module builds on
the last, and several mini-projects share a running **ERP / inventory
domain**, so by Module 12 you're doing real sales & inventory analysis with
Pandas.

## How this repo is organized

```
python-core-tutorial/
├── 01-python-basics/
│   ├── README.md          ← concepts + notes for the module
│   ├── examples.py        ← runnable, commented examples for every topic
│   └── mini_project.py    ← the module's mini project (solved)
├── 02-operators/
│   └── ...
...
└── 13-advanced-python/
```

Every module folder follows the same three-file pattern. Work through
`README.md` first, run `examples.py` topic by topic, then attempt
`mini_project.py` yourself before reading the provided solution.

## Sequence

| # | Module | Mini project |
|---|--------|---------------|
| 01 | Python Basics | Student/Employee Information CLI |
| 02 | Operators | Simple Calculator |
| 03 | Strings | Text/Data Cleaner |
| 04 | Data Structures | Inventory Data Manager |
| 05 | Control Flow | Inventory Stock Status Analyzer |
| 06 | Functions | Reusable ERP Utility Library |
| 07 | Object-Oriented Python | Agent/Tool/Memory class hierarchy (AI-architecture preview) |
| 08 | File & Data Handling | CSV → Python → Clean data → JSON pipeline |
| 09 | Exception Handling | Robust ERP API/File Processor |
| 10 | Comprehensions & Expressions | Inventory Filtering & Transformation |
| 11 | NumPy | Sales/Inventory Numerical Analysis |
| 12 | Pandas | ERP Sales & Inventory Analysis |
| 13 | Advanced Python | Production-style Python Service |

## Running the examples

You need Python 3.10+ (for `match/case` in Module 05 and modern type-hint
syntax in Module 13).

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt  # only needed from Module 11 onward
python 01-python-basics/examples.py
```

## Putting this on GitHub

```bash
cd python-core-tutorial
git init
git add .
git commit -m "Initial commit: Python Core modules 01-13"
git branch -M main
git remote add origin https://github.com/<your-username>/python-core-tutorial.git
git push -u origin main
```

(Create the empty repo on GitHub first — via github.com/new or `gh repo
create python-core-tutorial --public --source=. --push` if you have the
GitHub CLI installed.)

## Where this is headed

Module 07's mini project deliberately introduces an `Agent / LLM / Tools /
Memory / Retriever` class hierarchy — that's not filler, it's the seed of
an Agentic-AI architecture you'll build out later. Module 13 closes with a
layered "Production-style Python Service" that becomes the bridge to a
follow-on **Module 14: Python Project Structure & Engineering**.
