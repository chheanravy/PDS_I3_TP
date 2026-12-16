"""
Chapter 3 — Exercise 1
Find the square root of a number.
Run: python ex01_square_root.py
"""

import math

number = float(input("Enter a non-negative number: "))

if number < 0:
    print("Error: A real square root cannot be calculated for a negative number.")
else:
    result = math.sqrt(number)
    print(f"The square root of {number:g} is {result:g}.")
