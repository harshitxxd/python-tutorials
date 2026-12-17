"""Custom module used in modules_and_stdlib.py (Corey Schafer Tutorial 9)."""

print("Imported my_module...")

test = "Test String"


def find_index(to_search, target):
    """Find the index of a value in a sequence, or -1 if not found."""
    for i, value in enumerate(to_search):
        if value == target:
            return i
    return -1
