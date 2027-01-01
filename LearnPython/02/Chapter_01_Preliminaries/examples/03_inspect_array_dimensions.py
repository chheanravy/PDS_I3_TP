"""1.1 — Example 03: Inspect array dimensions."""

import numpy as np
a = np.array([1, 2, 3])
b = np.array([[1, 2, 3], [4, 5, 6]])
print(a.ndim, b.ndim)
print(b.shape, b.size)
