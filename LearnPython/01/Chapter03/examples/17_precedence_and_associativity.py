"""
Chapter 3, Sections 3.9.8–3.9.9 — Precedence and Associativity
Book pages 58–60

Precedence decides which operator is evaluated first.
Parentheses can make the intended order clear.
"""

print("10 + 5 / 5 =", 10 + 5 / 5)  # Division happens before addition.

# Multiplication and floor division have the same precedence and associate left-to-right.
print("3 * 4 // 6 =", 3 * 4 // 6)
print("3 * (4 // 6) =", 3 * (4 // 6))  # Parentheses change the order.

# Exponentiation associates right-to-left.
print("3 ** 4 ** 2 =", 3 ** 4 ** 2)      # Same as 3 ** (4 ** 2).
print("(3 ** 4) ** 2 =", (3 ** 4) ** 2)  # Parentheses force a different order.
