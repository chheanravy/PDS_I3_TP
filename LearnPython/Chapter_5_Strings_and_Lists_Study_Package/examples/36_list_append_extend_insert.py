"""5.2.6 Built-in List Methods — append(), extend() and insert()."""
values = [1, 2, 3, 4]
values.append(0)
print("After append(0):", values)

letters = ["x", "y", "z"]
numbers = [1, 2, 3]
letters.extend(numbers)
print("After extend:", letters)

positions = [1, 4, 23, 56, 90]
positions.insert(3, 32)  # Insert 32 at index 3 (the fourth position).
print("After insert:", positions)
