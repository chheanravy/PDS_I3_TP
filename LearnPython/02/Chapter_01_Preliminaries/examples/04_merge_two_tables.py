"""1.1 — Example 04: Merge two tables."""

import pandas as pd
students = pd.DataFrame({"ID": [101, 102], "Name": ["Dara", "Sokha"]})
scores = pd.DataFrame({"ID": [101, 102], "Score": [85, 90]})
result = pd.merge(students, scores, on="ID")
print(result)
