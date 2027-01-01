"""Chapter 01 — Exercise 05: Element-wise versus matrix product."""

import numpy as np
A = np.array([[1, 2], [3, 4]])
B = np.array([[2, 0], [1, 2]])
print("Element-wise:", A * B, sep="\n")
print("Matrix product:", A @ B, sep="\n")
