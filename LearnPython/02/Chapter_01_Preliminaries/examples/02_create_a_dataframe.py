"""1.1 — Example 02: Create a DataFrame."""

import pandas as pd
data = {"Name": ["Dara", "Sokha", "Bopha"],
        "Age": [20, 21, 19],
        "Score": [85.5, 90.0, 95.5]}
df = pd.DataFrame(data)
print(df)
print(df.shape)
