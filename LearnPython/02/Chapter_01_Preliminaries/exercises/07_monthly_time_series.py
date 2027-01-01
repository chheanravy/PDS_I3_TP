"""Chapter 01 — Exercise 07: Monthly time series."""

import pandas as pd
months = pd.date_range("2026-01-01", periods=4, freq="MS")
sales = pd.Series([100, 140, 120, 160], index=months)
print("Total:", sales.sum())
print("Maximum month:", sales.idxmax().strftime("%Y-%m"))
