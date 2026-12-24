"""Chapter 6 Program 2 — Print a dictionary of cubes for keys 1 to 4 (printed p. 168)."""

def print_cubes_dictionary():
    cubes = {}
    for number in range(1, 5):
        cubes[number] = number ** 3
    print(cubes)

if __name__ == "__main__":
    print_cubes_dictionary()

# Expected output: {1: 1, 2: 8, 3: 27, 4: 64}
