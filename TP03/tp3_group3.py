# TP03 - Programming for Data Science - Group 3
# Members: [Add and verify all group member names]

from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent

# Problem 5: Filtering and Sorting

# Step 1: Keep students with GPA at least 3.7.
df = pd.read_csv(DATA / "students.csv")
print(df[df["gpa"] >= 3.7][["name", "gpa"]])

# Step 2: Combine two conditions with elementwise AND.
cs_young = df[(df["major"] == "CS") & (df["age"] < 22)]
print(cs_young[["name", "major", "age"]])

# Step 3: Find students from Siem Reap or Kampot.
south = df[df["city"].isin(["Siem Reap", "Kampot"])]
print("Siem Reap or Kampot:", south["name"].tolist())

# Step 4: Sort by GPA and keep the three highest.
print(df.sort_values("gpa", ascending=False).head(3)[["name", "gpa"]])

# Step 5: Sort major ascending and GPA descending within each major.
ranked = df.sort_values(["major", "gpa"], ascending=[True, False])
print(ranked["name"].tolist())

# Discussion
# 1. Why use & and | rather than and/or, and why parentheses?
# The bitwise operators combine Boolean Series element by element; Python and/or expect a single truth value. Parentheses ensure comparisons happen before the operators.
# 2. Write a filter for students not from Phnom Penh.
# Use df[~(df["city"] == "Phnom Penh")]. The tilde reverses each Boolean result.
# 3. Does df.nlargest(3, "gpa") agree with Step 4?
# Yes, both return Rith, Sophea and Malis in this dataset.

# Problem 6: Creating New Columns

# Step 1: Convert GPA to a percentage of 4.0, rounded to one decimal.
import numpy as np

df = pd.read_csv(DATA / "students.csv")
df["gpa_percent"] = (df["gpa"] / 4.0 * 100).round(1)
print(df[["name", "gpa_percent"]])

# Step 2: Assign A, B or C using nested np.where.
df["grade"] = np.where(df["gpa"] >= 3.7, "A",
                       np.where(df["gpa"] >= 3.3, "B", "C"))
print(df[["name", "grade"]])

# Step 3: Apply a custom age classification function.
def age_group(age):
    if age < 20:
        return "teen"
    elif age <= 21:
        return "20-21"
    else:
        return "22+"

df["age_group"] = df["age"].apply(age_group)
print(df[["name", "age_group"]])

# Step 4: Convert the ID to text and concatenate a student code.
df["code"] = df["major"] + "-" + df["id"].astype(str)
print(df[["name", "code"]])

# Step 5: Display the four new columns.
print(df[["name", "gpa_percent", "grade", "age_group", "code"]])

# Discussion
# 1. Why does every row get a value without an explicit loop?
# Column arithmetic and np.where operate on arrays, and apply calls the function for each value internally.
# 2. When should you use np.where versus apply?
# Use np.where for simple vectorised conditional choices; apply is useful for a custom scalar function such as the age classification.
# 3. What happens without astype(str)?
# A TypeError occurs because pandas cannot concatenate integer IDs directly to text. The exact error wording depends on the pandas version.
