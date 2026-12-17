"""Chapter 4.5 — Required Arguments (textbook p. 93)."""

def print_lines(text):
    """This function requires exactly one argument."""
    print(text)

# Correct call: one argument is supplied.
print_lines("Hello Python")

# Uncomment the next line to see the TypeError caused by a missing argument:
# print_lines()
