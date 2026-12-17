"""Chapter 4.5 — Variable-length Arguments (textbook p. 95)."""

def print_info(arg1, *vartuple):
    """Display the first argument and any additional positional arguments."""
    print("Result is:")
    print(arg1)
    for value in vartuple:
        print(value)

# One argument:
print_info(10)

# Three arguments: arg1 receives 90; vartuple receives (60, 40).
print_info(90, 60, 40)
