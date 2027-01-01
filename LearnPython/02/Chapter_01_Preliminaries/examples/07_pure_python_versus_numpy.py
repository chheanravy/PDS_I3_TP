"""1.2 — Example 07: Pure Python versus NumPy."""

import numpy as np
numbers = [1, 2, 3, 4, 5]
result = []
for x in numbers:
    result.append(x * 2)
print(result)
arr = np.array(numbers)
print(arr * 2)
