"""Chapter 4.5 — Default Arguments (textbook p. 94)."""

def print_info(name, age=35):
    """Use age 35 when the caller does not provide an age."""
    print("Name:", name)
    print("Age:", age)

# The supplied age overrides the default value.
print_info(age=20, name="John")

# Since age is omitted, the default value 35 is used.
print_info(name="John")
