"""Chapter 4 — Program 9: Factorial using recursion (textbook p. 109)."""

def fact(n):
    """Return n factorial using recursion."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative values.")
    if n == 0 or n == 1:  # Base cases.
        return 1
    return n * fact(n - 1)  # Recursive case.

def main():
    number = int(input("Enter a number: "))
    if number < 0:
        print("Factorial for negative values does not exist.")
    else:
        print("Factorial of", number, "is", fact(number))

if __name__ == "__main__":
    main()

# Textbook sample: factorial(6) -> 720.
