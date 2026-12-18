"""5.2.2 Lists are Mutable — Change an item using its index."""
values = [10, 20, 30, 40]
print("Before:", values)
print("Second item:", values[1])
values[3] = 50
print("After changing index 3:", values)
print("Last item with negative index:", values[-1])
