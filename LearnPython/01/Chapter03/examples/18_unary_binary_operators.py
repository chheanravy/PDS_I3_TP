"""
Chapter 3, page 60 — Unary and Binary Operators

A unary operator works with one operand.
A binary operator works with two operands.
"""

x = 12

# Unary operators have one operand.
print("+x =", +x)  # Positive sign.
print("-x =", -x)  # Negative sign.
print("~x =", ~x)  # Bitwise inversion; equals -(x + 1) for integers.

# Binary operators use two operands.
a = 5
b = 2
print("a + b =", a + b)
print("a * b =", a * b)
print("a < b =", a < b)
