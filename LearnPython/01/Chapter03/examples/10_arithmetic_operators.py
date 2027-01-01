"""
Chapter 3, Section 3.9.1 — Arithmetic Operators
Book pages 51–52

Arithmetic operators perform mathematical calculations.
"""

x = 10
y = 12

print("Addition x + y:", x + y)            # 22
print("Subtraction x - y:", x - y)         # -2
print("Multiplication x * y:", x * y)      # 120
print("Division x / y:", x / y)            # 0.8333...
print("Modulus x % y:", x % y)             # 10: remainder
print("Exponent x ** y:", x ** y)          # 10 to the power of 12
print("Floor division x // y:", x // y)    # 0: floor of the quotient

# The book's result for 10 / 12 is 0 because its examples use Python 2.
# This Python 3 version returns 0.8333...; use // when floor division is intended.
