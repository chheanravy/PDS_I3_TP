"""6.1.6 Variable-length Argument Tuples — *args collects arguments into a tuple."""
def traverse(*items):
    print("Collected arguments:", items)
    print("Type:", type(items).__name__)
    for item in items:
        print(item)

traverse(1, 2, 3, 4, 5)
