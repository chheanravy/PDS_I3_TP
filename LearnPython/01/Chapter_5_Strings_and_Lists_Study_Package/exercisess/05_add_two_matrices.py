"""Chapter 5 Program 5 — Add two matrices (printed p. 135)."""

def add_matrices(matrix_a, matrix_b):
    """Return element-by-element sum of two matrices of equal dimensions."""
    if len(matrix_a) != len(matrix_b):
        raise ValueError("Matrices must have the same number of rows.")
    if not matrix_a:
        return []
    if any(len(a) != len(b) for a, b in zip(matrix_a, matrix_b)):
        raise ValueError("Matrices must have the same number of columns in each row.")

    result = []
    for row_a, row_b in zip(matrix_a, matrix_b):
        result.append([a + b for a, b in zip(row_a, row_b)])
    return result

def main():
    matrix_a = [
        [4, 8, 18],
        [3, 19, 12],
        [15, 6, 9],
    ]
    matrix_b = [
        [8, 32, 23],
        [12, 1, 15],
        [5, 12, 3],
    ]
    print("Sum of matrices:")
    for row in add_matrices(matrix_a, matrix_b):
        print(row)

if __name__ == "__main__":
    main()

# Textbook expected output:
# [12, 40, 41]
# [15, 20, 27]
# [20, 18, 12]
