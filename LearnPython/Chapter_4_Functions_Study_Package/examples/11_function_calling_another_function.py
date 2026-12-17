"""Chapter 4.4 — Calling a Function from Another Function (textbook p. 91)."""

def print_lines():
    """Display two greeting lines."""
    print("Hello Python!!")
    print("Welcome to Python Programming!!")

def new_print():
    """Call print_lines() twice."""
    print_lines()
    print_lines()

# Calling new_print() runs print_lines() twice.
new_print()
