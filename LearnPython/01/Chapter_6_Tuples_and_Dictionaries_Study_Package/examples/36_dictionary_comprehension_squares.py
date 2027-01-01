"""6.2.1 and Program 1 — Build a dictionary of numbers and their squares."""
n = 7
squares = {number: number * number for number in range(1, n + 1)}
print(squares)
