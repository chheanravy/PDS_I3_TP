"""1.3.5 — Example 18: Linear system."""

from scipy.linalg import solve
A = [[2, 1], [1, 3]]
b = [5, 6]
x = solve(A, b)
print(x)
