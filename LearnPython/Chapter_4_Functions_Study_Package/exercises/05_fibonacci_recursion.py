"""Chapter 4 — Program 5: Fibonacci sequence using recursion (pp. 105–106)."""

def fib_rec(x):
    """Return the Fibonacci number at zero-based position x."""
    if x < 0:
        raise ValueError("The position cannot be negative.")
    if x <= 1:  # Base cases: F(0)=0 and F(1)=1.
        return x
    return fib_rec(x - 1) + fib_rec(x - 2)  # Recursive case.

def main():
    num_terms = int(input("How many terms? "))
    if num_terms < 0:
        print("Please enter zero or a positive number.")
        return
    for i in range(num_terms):
        print(fib_rec(i))

if __name__ == "__main__":
    main()

# Textbook sample: 12 terms -> 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89.
# This direct recursive method is for learning; it is slow for large term counts.
