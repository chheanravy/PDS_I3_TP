"""Chapter 4 — Program 2: Display the factors of a number (textbook p. 104)."""

def factors(a):
    """Print every positive factor of a."""
    if a <= 0:
        raise ValueError("Please enter a positive integer.")
    for i in range(1, a + 1):
        if a % i == 0:
            print(i)

def main():
    number = int(input("Enter a positive integer: "))
    print("Factors of", number, "are:")
    factors(number)

if __name__ == "__main__":
    main()

# Textbook test: factors(70) prints 1, 2, 5, 7, 10, 14, 35, 70.
