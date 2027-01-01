"""Chapter 01 — Exercise 18: Mini-project: sales cleaning."""

import pandas as pd
from io import StringIO
csv = "ID,Category,Quantity,Price\n1,Food,2,5\n2,Books,1,12\n2,Books,1,12\n3,Food,3,5\n4,Books,,8\n"
df = pd.read_csv(StringIO(csv))
clean = df.drop_duplicates().dropna(subset=["Quantity"]).copy()
clean["Revenue"] = clean["Quantity"] * clean["Price"]
print(clean.to_string(index=False))
print("Total:", clean["Revenue"].sum())
print(clean.groupby("Category")["Revenue"].sum())
