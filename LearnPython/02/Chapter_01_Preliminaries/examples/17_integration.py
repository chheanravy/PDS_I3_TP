"""1.3.5 — Example 17: Integration."""

from scipy.integrate import quad
def f(x):
    return x ** 2
value, error = quad(f, 0, 2)
print(value)
