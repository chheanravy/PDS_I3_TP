"""
Chapter 3 — Exercise 5
Check whether an integer is even or odd.
Run: python ex05_even_or_odd.py
"""

number = int(input("Enter an integer: "))

if number % 2 == 0:
    print(f"{number} is an even number.")
else:
    print(f"{number} is an odd number.")
