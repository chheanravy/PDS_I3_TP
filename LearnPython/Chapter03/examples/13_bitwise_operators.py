"""
Chapter 3, Section 3.9.4 — Bitwise Operators
Book pages 55–56

Bitwise operators work on the binary representation of integers.
The examples use x = 10 (1010) and y = 12 (1100).
"""

x = 10  # Binary: 0000 1010
y = 12  # Binary: 0000 1100

print("x & y (AND):", x & y)   # 8: common 1-bits.
print("x | y (OR):", x | y)    # 14: bits set in either operand.
print("x ^ y (XOR):", x ^ y)   # 6: bits set in exactly one operand.
print("~x (inverse):", ~x)     # -11 in Python's signed integer representation.
print("x << 2:", x << 2)       # 40: shift bits left by 2 positions.
print("x >> 2:", x >> 2)       # 2: shift bits right by 2 positions.
