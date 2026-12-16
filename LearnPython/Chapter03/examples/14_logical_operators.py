"""
Chapter 3, Section 3.9.5 — Logical Operators
Book pages 56–57

Logical operators combine or reverse Boolean conditions.
"""

x = True
y = False

print("x and y:", x and y)  # True only when both are True.
print("x or y:", x or y)    # True when at least one is True.
print("not x:", not x)      # Reverses True to False.
print("not y:", not y)      # Reverses False to True.

# Logical operators are useful for combining conditions.
age = 20
has_id = True
print("Can enter:", age >= 18 and has_id)
