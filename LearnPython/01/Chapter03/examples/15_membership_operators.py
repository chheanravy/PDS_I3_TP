"""
Chapter 3, Section 3.9.6 — Membership Operators
Book page 57

'in' and 'not in' check whether an item exists in a sequence.
"""

x = 10
y = 12
numbers = [21, 13, 10, 17]

# Check whether x exists in the list.
if x in numbers:
    print("x is present in the list")
else:
    print("x is not present in the list")

# Check whether y does not exist in the list.
if y not in numbers:
    print("y is not present in the list")
else:
    print("y is present in the list")
