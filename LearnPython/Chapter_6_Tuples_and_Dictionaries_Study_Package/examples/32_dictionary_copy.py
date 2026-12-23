"""6.2.7 — copy() creates a shallow copy of a dictionary."""
original = {"name": "John", "age": 27}
duplicate = original.copy()
original["age"] = 30
print("Original:", original)
print("Copied:", duplicate)
