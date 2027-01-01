"""Chapter 01 — Exercise 17: OLS numerical coefficients."""

import numpy as np
hours = np.array([1, 2, 3])
scores = np.array([52, 65, 71])
X = np.column_stack([np.ones(len(hours)), hours])
beta = np.linalg.lstsq(X, scores, rcond=None)[0]
print("Intercept/slope:", beta.round(4))
