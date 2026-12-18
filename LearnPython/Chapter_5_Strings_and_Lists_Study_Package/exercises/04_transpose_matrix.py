"""Chapter 5 Program 4 — Transpose a matrix (printed p. 135)."""

def transpose_matrix(matrix):
    """Return the transpose of a non-empty rectangular matrix."""
    if not matrix or not matrix[0]:
        raise ValueError("Matrix must not be empty.")
    column_count = len(matrix[0])
    if any(len(row) != column_count for row in matrix):
        raise ValueError("All matrix rows must have the same length.")

    transposed = []
    for column in range(column_count):
        new_row = []
        for row in range(len(matrix)):
            new_row.append(matrix[row][column])
        transposed.append(new_row)
    return transposed

def main():
    matrix = [
        [4, 8],
        [3, 19],
        [15, 6],
    ]
    print("Original matrix:")
    for row in matrix:
        print(row)
    print("Transposed matrix:")
    for row in transpose_matrix(matrix):
        print(row)

if __name__ == "__main__":
    main()

# Textbook expected transpose:
# [4, 3, 15]
# [8, 19, 6]
