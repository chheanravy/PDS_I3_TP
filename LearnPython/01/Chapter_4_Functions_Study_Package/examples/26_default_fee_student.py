"""Chapter 4.5 — Check Your Understanding: Default Student Fee (textbook p. 95)."""

def print_info(name, fees=25000):
    """Display the student's name and fee; default fee is 25000."""
    print("Name:", name)
    print("Fees:", fees)

# First call supplies a different fee.
print_info(fees=20000, name="Jack")

# Second call uses the default fee.
print_info(name="Ravy")
