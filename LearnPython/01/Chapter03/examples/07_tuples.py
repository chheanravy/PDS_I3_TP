"""
Chapter 3, Section 3.8.4 — Tuples
Book pages 47–48

A tuple stores an ordered sequence of items and uses parentheses.
Unlike a list, a tuple is immutable: its items cannot be reassigned.
"""

third = (7, "eight", 9, 10.0)
print("Tuple:", third)
print("First item:", third[0])

# This is allowed for a list but not for a tuple.
# We catch the expected error so the whole example can finish running.
try:
    third[0] = "seven"
except TypeError as error:
    print("Changing a tuple item causes:", error)

# Compare with a mutable list.
first = [7, "eight", 9, 10.0]
first[0] = "seven"
print("List after changing its first item:", first)
