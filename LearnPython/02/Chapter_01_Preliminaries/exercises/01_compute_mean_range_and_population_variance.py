"""Chapter 01 — Exercise 01: Compute mean, range and population variance."""

import numpy as np
x = np.array([70, 80, 90])
print(np.mean(x))
print(np.max(x) - np.min(x))
print(round(np.var(x), 2))
