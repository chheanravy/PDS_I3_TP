"""Chapter 01 — Exercise 16: Standardization."""

import numpy as np
from sklearn.preprocessing import StandardScaler
X = np.array([[10], [20], [30]])
z = StandardScaler().fit_transform(X)
print(z.round(4).ravel())
print("Mean/std:", round(z.mean(), 4), round(z.std(), 4))
