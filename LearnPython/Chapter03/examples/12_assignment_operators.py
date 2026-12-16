"""
Chapter 3, Section 3.9.3 — Assignment Operators
Book pages 54–55

Assignment operators update the value stored in a variable.
"""

a = 10
print("Starting a =", a)

a += 3   # Same as a = a + 3.
print("After a += 3:", a)

a -= 2   # Same as a = a - 2.
print("After a -= 2:", a)

a *= 4   # Same as a = a * 4.
print("After a *= 4:", a)

a /= 2   # Same as a = a / 2.
print("After a /= 2:", a)

a %= 5   # Store the remainder after division by 5.
print("After a %= 5:", a)

a **= 3  # Same as a = a ** 3.
print("After a **= 3:", a)

a //= 2  # Store the floor-division result.
print("After a //= 2:", a)
