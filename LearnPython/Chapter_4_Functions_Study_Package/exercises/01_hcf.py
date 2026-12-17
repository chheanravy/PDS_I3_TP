"""Chapter 4 — Program 1: Find the HCF of two given numbers (textbook p. 104)."""

def hcf(a, b):
    """Return the highest common factor using the textbook's divisor-search method."""
    if a <= 0 or b <= 0:
        raise ValueError("Please enter positive integers.")

    small = min(a, b)
    result = 1
    for i in range(1, small + 1):
        if a % i == 0 and b % i == 0:
            result = i
    return result

def main():
    a = int(input("Enter the first positive integer: "))
    b = int(input("Enter the second positive integer: "))
    print("HCF =", hcf(a, b))

if __name__ == "__main__":
    main()

# Textbook test cases: hcf(20, 40) -> 20; hcf(529, 456) -> 1.
