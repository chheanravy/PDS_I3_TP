"""
Chapter 3, Sections 3.8.6–3.8.7 — Boolean, Sets and type()
Book pages 48–50

Boolean values are True and False.
A set is an unordered collection that removes duplicate values.
type() reports the type of an object.
"""

a = True
x = False

print("a:", a, "| type:", type(a))
print("x:", x, "| type:", type(x))

# Creating a set from a list removes repeated values.
set1 = set([1, 2, 4, 1, 2, 8, 5, 4])
set2 = set([1, 9, 3, 2, 5])

print("Set 1:", set1)
print("Set 2:", set2)

# Set operations: & intersection, | union, - difference, ^ symmetric difference.
print("Intersection:", set1 & set2)
print("Union:", set1 | set2)
print("Difference (set1 - set2):", set1 - set2)
print("Symmetric difference:", set1 ^ set2)

# type() can inspect different kinds of objects.
print("Type of 10:", type(10))
print("Type of 'hello':", type("hello"))
print("Type of a tuple:", type((1, 2, 3)))
print("Type of a list:", type([1, 2, 3]))
