"""Chapter 6 Program 5 — Print a tuple of cubes from 1 through 15 (printed p. 169)."""

def cubes_tuple():
    values = []
    for number in range(1, 16):
        values.append(number ** 3)
    return tuple(values)

if __name__ == "__main__":
    print(cubes_tuple())
