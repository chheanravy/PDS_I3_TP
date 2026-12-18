"""5.2.1 Copying a List — copy.copy() creates a shallow copy."""
from copy import copy

list_original = [1, 2, 3, 4]
list_copy = copy(list_original)
list_original.append(10)

print("Original:", list_original)
print("Copied list:", list_copy)
