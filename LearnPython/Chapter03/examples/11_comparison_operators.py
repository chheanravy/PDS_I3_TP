"""
Chapter 3, Section 3.9.2 — Comparison Operators
Book pages 52–54

Comparison operators compare two values and return True or False.
"""

x = 10
y = 12

print("x == y:", x == y)  # Equal?
print("x != y:", x != y)  # Not equal? (Python 3 form of old <>.)
print("x > y:", x > y)    # Greater than?
print("x < y:", x < y)    # Less than?
print("x <= y:", x <= y)  # Less than or equal?
print("x >= y:", x >= y)  # Greater than or equal?

# A comparison can be used to choose which message to display.
if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")
