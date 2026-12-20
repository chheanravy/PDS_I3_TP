"""6.1.4 — The number of targets must match the number of values."""
try:
    x, y = (1, 2, 3, 4)
except ValueError as error:
    print("Expected unpacking error:", error)

x, y, z = (1, 2, 3)
print("Correct unpacking:", x, y, z)
