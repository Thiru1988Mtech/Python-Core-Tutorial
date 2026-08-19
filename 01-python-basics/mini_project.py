"""
Mini Project — Student/Employee Information CLI

A tiny interactive program exercising: input(), type conversion, print
formatting, None handling, and naming conventions from Module 01.
"""

MAX_NAME_LENGTH = 50


def collect_person_info(name: str = None, age_str: str = None, role: str = None) -> dict:
    """Build a person record. Pass args directly for non-interactive testing,
    or leave them None to prompt via input()."""
    if name is None:
        name = input("Name: ").strip()
    if age_str is None:
        age_str = input("Age: ").strip()
    if role is None:
        role = input("Role (student/employee): ").strip().lower()

    age = int(age_str) if age_str.isdigit() else None   # explicit conversion, guarded

    record = {
        "name": name[:MAX_NAME_LENGTH],
        "age": age,
        "role": role,
        "is_adult": (age is not None) and (age >= 18),
    }
    return record


def display_record(record: dict) -> None:
    print("-" * 30)
    print(f"Name    : {record['name']}")
    print(f"Age     : {record['age'] if record['age'] is not None else 'unknown'}")
    print(f"Role    : {record['role'].title()}")
    print(f"Adult?  : {record['is_adult']}")
    print("-" * 30)


if __name__ == "__main__":
    # Non-interactive demo data so this runs unattended.
    demo_people = [
        ("Asha", "17", "student"),
        ("Ravi", "34", "employee"),
        ("Meera", "abc", "student"),   # bad age input -> becomes None
    ]
    for n, a, r in demo_people:
        display_record(collect_person_info(n, a, r))

    # To run fully interactively instead, comment the loop above and use:
    # display_record(collect_person_info())
