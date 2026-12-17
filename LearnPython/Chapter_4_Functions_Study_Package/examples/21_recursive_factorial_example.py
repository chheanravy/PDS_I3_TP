"""Chapter 4.8 — Recursive Function: Factorial (textbook p. 98)."""

def fact_rec(x):
    """Return x factorial using recursion."""
    if x < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if x == 0 or x == 1:  # Base case stops recursion.
        return 1
    return x * fact_rec(x - 1)  # Recursive case.

print("fact_rec(4) =", fact_rec(4))    # 24
print("fact_rec(10) =", fact_rec(10))  # 3628800
