"""Chapter 01 — Exercise 09: Clean and group."""

import pandas as pd
df = pd.DataFrame({"Class": ["A", "A", "B", "B"], "Score": [70, None, 90, 80]})
print("Missing:", df["Score"].isna().sum())
clean = df.dropna(subset=["Score"])
print(clean.groupby("Class")["Score"].mean())
