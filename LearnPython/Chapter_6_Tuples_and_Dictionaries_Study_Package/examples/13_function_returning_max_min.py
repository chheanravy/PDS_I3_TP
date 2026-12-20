"""6.1.5 — A function can return maximum and minimum as a tuple."""
def max_min(values):
    return max(values), min(values)

numbers = (10, 3, 2, 100, 72, 67)
largest, smallest = max_min(numbers)
print("Both values:", max_min(numbers))
print("Maximum:", largest)
print("Minimum:", smallest)
