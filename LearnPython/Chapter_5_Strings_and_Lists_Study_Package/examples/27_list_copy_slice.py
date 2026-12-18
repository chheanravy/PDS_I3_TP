"""5.2.1 Copying a List — [:] creates a separate shallow copy."""
list_original = [1, 2, 3, 4]
list_copy = list_original[:]

list_original.append(10)
print("Original:", list_original)
print("Copied list:", list_copy)
print("Same object:", list_original is list_copy)
