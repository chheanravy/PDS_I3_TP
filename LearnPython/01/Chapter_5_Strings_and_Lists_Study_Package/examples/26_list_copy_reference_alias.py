"""5.2.1 Copying a List — Assignment creates an alias, not a separate list."""
list_original = [1, 2, 3, 4]
list_copy = list_original  # Both names refer to the same list.

list_original.append(10)
print("Original:", list_original)
print("Alias copy:", list_copy)
print("Same object:", list_original is list_copy)
