"""Chapter 6 Program 1 — Dictionary of (i, i*i) for i from 1 to n (printed p. 168)."""

def make_square_dictionary(n):
    """Return {i: i*i} for all integers from 1 through n."""
    return {i: i * i for i in range(1, n + 1)}

def main():
    n = int(input("Enter an integer n: "))
    print(make_square_dictionary(n))

if __name__ == "__main__":
    main()

# Example input: 7
# Example output: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49}
