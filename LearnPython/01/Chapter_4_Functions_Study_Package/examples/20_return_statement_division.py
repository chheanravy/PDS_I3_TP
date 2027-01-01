"""Chapter 4.7 — The return Statement (textbook pp. 97–98)."""

def div(arg1, arg2):
    """Divide arg1 by arg2 and return the result."""
    if arg2 == 0:
        raise ValueError("The divisor cannot be zero.")
    division = arg1 / arg2
    return division

arg3 = div(20, 10)
print("division:", arg3)  # Expected output: 2.0 in Python 3.
