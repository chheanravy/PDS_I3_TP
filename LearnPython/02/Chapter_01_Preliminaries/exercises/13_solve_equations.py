"""Chapter 01 — Exercise 13: Solve equations."""

import numpy as np
from scipy.linalg import solve
A = np.array([[1, 1], [2, -1]])
b = np.array([7, 2])
x = solve(A, b)
print("Solution:", x)
print("Verified:", np.allclose(A @ x, b))
