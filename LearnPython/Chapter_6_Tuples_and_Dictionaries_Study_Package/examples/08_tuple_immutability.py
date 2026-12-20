"""6.1.3 Tuples are Immutable — Items cannot be reassigned."""
values = (12, 15, "Python", 2.3)
print("Original tuple:", values)
try:
    values[2] = "Hello"
except TypeError as error:
    print("Expected TypeError:", error)
