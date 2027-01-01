"""
Chapter 3, Sections 3.11.1–3.11.4 — String Operations
Book pages 62–63

Demonstrates concatenation, repetition, indexing and slicing.
"""

test = "Test string"

# Concatenation joins strings end-to-end.
print("Concatenation:", "Hello" + test)

# Repetition repeats the same string.
print("Repetition:", "Spam" * 3)

# Index 3 accesses the fourth character.
print("Character at index 3:", test[3])

# Slices include the start index and exclude the end index.
print("test[1:7]:", test[1:7])
print("test[:3]:", test[:3])
print("test[2:]:", test[2:])
