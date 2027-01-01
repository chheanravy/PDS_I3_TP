"""
Chapter 3 — Exercise 8
Display the Fibonacci sequence for n terms.
Run: python ex08_fibonacci_sequence.py
"""

terms = int(input("How many Fibonacci terms do you want? "))

if terms <= 0:
    print("Please enter a positive integer.")
else:
    first, second = 0, 1
    sequence = []

    for _ in range(terms):
        sequence.append(first)
        first, second = second, first + second

    print("Fibonacci sequence:")
    print(*sequence, sep=", ")
