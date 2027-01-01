"""5.2.6 Built-in List Methods — sort(), reverse(), max(), min() and sum()."""
numbers = [4, 2, 5, 8, 1, 9]
print("Original:", numbers)
numbers.sort()
print("Sorted ascending:", numbers)
numbers.reverse()
print("Reversed:", numbers)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
