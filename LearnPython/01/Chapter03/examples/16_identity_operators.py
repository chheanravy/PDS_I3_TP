"""
Chapter 3, Section 3.9.7 — Identity Operators
Book page 58

'is' checks whether two references point to the same object.
'is not' checks whether they point to different objects.
Use == when you want to compare values.
"""

x = [12]
y = x          # y refers to the same list object as x.
z = [12]       # z is a different list with equal contents.

print("x is y:", x is y)       # True: same object.
print("x is z:", x is z)       # False: different objects.
print("x == z:", x == z)       # True: equal contents.
print("x is not z:", x is not z)
