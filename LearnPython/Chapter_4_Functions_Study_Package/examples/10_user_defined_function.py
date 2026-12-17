"""Chapter 4.4 — User-defined Function (textbook pp. 89–92)."""

def print_lines():
    """Display the two greeting lines used in the textbook."""
    print("Hello Python!!")
    print("Welcome to Python Programming!!")

# Defining a function does not execute its body.
print("Function object type:", type(print_lines))
print("\nCalling print_lines():")
print_lines()
