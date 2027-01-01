"""Chapter 01 — Exercise 06: Join related tables."""

import pandas as pd
names = pd.DataFrame({"ID": [1, 2], "Name": ["Dara", "Sokha"]})
scores = pd.DataFrame({"ID": [2, 1], "Score": [81, 95]})
merged = names.merge(scores, on="ID", validate="one_to_one")
print(merged)
