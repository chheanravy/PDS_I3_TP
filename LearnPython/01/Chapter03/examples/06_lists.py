"""
Chapter 3, Section 3.8.3 — Lists
Book pages 47–48

A list is an ordered, indexable and mutable collection.
Lists use square brackets and can contain different data types.
"""

first = [1, "two", 3.0, "four"]  # A list with mixed data types.
second = ["five", 6]

print("First list:", first)
print("Second list:", second)

# + joins two lists into a new list.
print("Concatenation:", first + second)

# * repeats the list.
print("Repetition:", second * 3)

# Slicing returns part of the list. The end index is excluded.
print("Sub-list:", first[0:2])

# Lists are mutable: an item can be changed using its index.
first[0] = "one"
print("First list after changing index 0:", first)
