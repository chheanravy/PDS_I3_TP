"""Chapter 01 — Exercise 10: Index alignment."""

import pandas as pd
a = pd.Series([10, 20], index=["A", "B"])
b = pd.Series([100, 200], index=["B", "A"])
print(a + b)
