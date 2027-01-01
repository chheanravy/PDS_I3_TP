"""1.3.5 — Example 19: Optimization."""

from scipy.optimize import minimize_scalar
def f(x):
    return (x - 3) ** 2 + 2
result = minimize_scalar(f)
print(round(result.x, 4), round(result.fun, 4))
