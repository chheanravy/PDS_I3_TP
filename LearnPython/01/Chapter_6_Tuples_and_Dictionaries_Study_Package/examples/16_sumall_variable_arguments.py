"""6.1.6 — sumall() accepts any number of positional arguments."""
def sumall(*numbers):
    total = 0
    for number in numbers:
        total += number
    return total

print(sumall(1, 2, 3, 4, 5, 6, 7))
print(sumall(10, 20))
print(sumall())
