"""Chapter 4 — Program 6: Sum natural numbers using recursion (textbook p. 106)."""

def sum_rec(n):
    """Return the sum 1 + 2 + ... + n using recursion."""
    if n < 0:
        raise ValueError("Enter a non-negative integer.")
    if n <= 1:  # Base cases: sum_rec(0)=0 and sum_rec(1)=1.
        return n
    return n + sum_rec(n - 1)  # Recursive case.

def main():
    number = int(input("Enter a non-negative integer: "))
    print("Sum =", sum_rec(number))

if __name__ == "__main__":
    main()

# Textbook tests: sum_rec(3) -> 6; sum_rec(25) -> 325.
