"""Chapter 01 — Exercise 04: Array dimensions."""

import numpy as np
a = np.arange(1, 7).reshape(2, 3)
print(a)
print(a.ndim, a.shape, a.size)
