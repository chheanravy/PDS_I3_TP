"""5.2.4 Deleting Elements — pop(), del and remove()."""
values = [10, 20, 30, 40]
removed_by_pop = values.pop(2)
print("After pop(2):", values)
print("Value returned by pop:", removed_by_pop)

letters = ["w", "x", "y", "z"]
del letters[1]
print("After del letters[1]:", letters)

numbers = [10, 20, 30, 40]
numbers.remove(10)
print("After remove(10):", numbers)
