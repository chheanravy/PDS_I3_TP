"""Chapter 01 — Exercise 12: Definite integral."""

from scipy.integrate import quad
def f(x):
    return 2 * x + 1
area, error = quad(f, 0, 3)
print("Integral:", round(area, 4))
