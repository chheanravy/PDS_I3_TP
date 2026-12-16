"""
Chapter 3, Section 3.8.1 — Numeric Data
Book pages 45–46

This example demonstrates integers, floating-point numbers and division.
"""

num1 = 2       # int: a whole number.
num2 = 2.5     # float: a number with a decimal part.

print("num1 =", num1, "| type:", type(num1))
print("num2 =", num2, "| type:", type(num2))

# In Python 3, / performs true division, even when both values are integers.
print("5 / 2 =", 5 / 2)  # 2.5

# A float operand also produces a floating-point result.
print("5.0 / 2 =", 5.0 / 2)  # 2.5

# // performs floor division; % returns the remainder.
print("5 // 2 =", 5 // 2)  # 2
print("5 % 2 =", 5 % 2)    # 1
