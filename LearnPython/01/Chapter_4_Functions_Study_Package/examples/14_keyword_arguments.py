"""Chapter 4.5 — Keyword Arguments (textbook p. 93)."""

def print_info(name, age):
    """Display a person's name and age."""
    print("Name:", name)
    print("Age:", age)

# Keyword arguments are matched by parameter name, so order can change.
print_info(age=15, name="John")
