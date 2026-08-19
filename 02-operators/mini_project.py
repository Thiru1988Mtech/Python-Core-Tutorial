"""
Mini Project — Simple Calculator

Exercises arithmetic, comparison, and assignment operators, plus basic
input validation and exception handling (a light preview of Module 09).
"""

OPERATIONS = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "*": lambda x, y: x * y,
    "/": lambda x, y: x / y if y != 0 else None,
    "//": lambda x, y: x // y if y != 0 else None,
    "%": lambda x, y: x % y if y != 0 else None,
    "**": lambda x, y: x ** y,
}


def calculate(x: float, op: str, y: float):
    if op not in OPERATIONS:          # membership operator
        raise ValueError(f"Unsupported operator: {op}")
    result = OPERATIONS[op](x, y)
    if result is None:
        raise ZeroDivisionError("Division by zero")
    return result


def run_demo():
    test_cases = [
        (10, "+", 5),
        (10, "-", 5),
        (10, "*", 5),
        (10, "/", 5),
        (10, "/", 0),     # triggers ZeroDivisionError, handled below
        (10, "//", 3),
        (10, "%", 3),
        (2, "**", 8),
    ]
    for x, op, y in test_cases:
        try:
            print(f"{x} {op} {y} = {calculate(x, op, y)}")
        except (ValueError, ZeroDivisionError) as e:
            print(f"{x} {op} {y} -> Error: {e}")


if __name__ == "__main__":
    run_demo()

    # Interactive version:
    # x = float(input("First number: "))
    # op = input("Operator (+ - * / // % **): ").strip()
    # y = float(input("Second number: "))
    # print(calculate(x, op, y))
