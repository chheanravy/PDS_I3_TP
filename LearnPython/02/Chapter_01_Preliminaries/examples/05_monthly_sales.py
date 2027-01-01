"""1.1 — Example 05: Monthly sales."""

import pandas as pd
dates = pd.date_range("2026-01-01", periods=6, freq="MS")
sales = [1000, 1500, 1300, 2100, 1900, 2800]
ts = pd.Series(sales, index=dates)
print(ts)
