"""1.3.2 — Example 13: Series and index alignment."""

import pandas as pd
a = pd.Series([10, 20], index=["A", "B"])
b = pd.Series([30, 40], index=["B", "A"])
print(a + b)
