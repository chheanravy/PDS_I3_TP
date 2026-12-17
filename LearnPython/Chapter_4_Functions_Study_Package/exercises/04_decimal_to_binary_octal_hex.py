"""Chapter 4 — Program 4: Decimal to binary, octal and hexadecimal (p. 105)."""

def bin_oct_hex(a):
    """Display the binary, octal and hexadecimal equivalents of an integer."""
    print(bin(a), "binary equivalent")
    print(oct(a), "octal equivalent")
    print(hex(a), "hexadecimal equivalent")

def main():
    number = int(input("Enter a decimal integer: "))
    bin_oct_hex(number)

if __name__ == "__main__":
    main()

# Textbook test: bin_oct_hex(10).
# Python 3 output uses 0b1010, 0o12 and 0xa.
