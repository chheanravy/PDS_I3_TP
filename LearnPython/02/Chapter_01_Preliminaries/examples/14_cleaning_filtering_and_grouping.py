"""1.3.2 — Example 14: Cleaning, filtering and grouping."""

import pandas as pd
df = pd.DataFrame({"Class": ["A", "A", "B", "B"],
                   "Score": [80, 90, None, 100]})
print(df["Score"].isna())
clean = df.dropna(subset=["Score"])
print(clean[clean["Score"] >= 90])
print(clean.groupby("Class")["Score"].mean())
