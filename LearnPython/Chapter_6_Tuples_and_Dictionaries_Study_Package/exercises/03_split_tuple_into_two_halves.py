"""Chapter 6 Program 3 — Print the two halves of a tuple (printed p. 169)."""

def split_tuple(values):
    """Split a tuple into two slices at its midpoint."""
    midpoint = len(values) // 2
    return values[:midpoint], values[midpoint:]

def main():
    values = (1, 3, 5, 7, 9, 2, 4, 6, 8, 10)
    first_half, second_half = split_tuple(values)
    print(first_half)
    print(second_half)

if __name__ == "__main__":
    main()

# Expected output:
# (1, 3, 5, 7, 9)
# (2, 4, 6, 8, 10)
