"""Chapter 6 Program 4 — Create a tuple of even numbers from a tuple (printed p. 169)."""

def even_values(values):
    even_list = []
    for value in values:
        if value % 2 == 0:
            even_list.append(value)
    return tuple(even_list)

def main():
    values = (12, 7, 38, 56, 78)
    print(even_values(values))

if __name__ == "__main__":
    main()

# Expected output: (12, 38, 56, 78)
