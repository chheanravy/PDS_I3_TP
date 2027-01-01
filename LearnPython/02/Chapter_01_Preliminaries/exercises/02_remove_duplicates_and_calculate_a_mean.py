"""Chapter 01 — Exercise 02: Remove duplicates and calculate a mean."""

import pandas as pd
df = pd.DataFrame({"Score": [80, 90, 80, None]})
clean = df.drop_duplicates().dropna()
print(clean["Score"].mean())
