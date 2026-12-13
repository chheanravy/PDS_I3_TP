# TP03 - Programming for Data Science - Group 5
# Members: [Add and verify all group member names]

from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent

# Problem 9: Grouping and Aggregating

# Step 1: Calculate mean GPA by major.
df = pd.read_csv(DATA / "students.csv")
print(df.groupby("major")["gpa"].mean().round(2))

# Step 2: Build a summary using named aggregations.
summary = df.groupby("major").agg(
    students=("name", "count"),
    mean_gpa=("gpa", "mean"),
    max_gpa=("gpa", "max"),
    mean_age=("age", "mean"),
).round(2)
print(summary)

# Step 3: Group by major and gender, then unstack genders into columns.
print(df.groupby(["major", "gender"])["gpa"].mean().round(2).unstack())

# Step 4: Find each major’s highest-GPA student using row labels.
best_rows = df.groupby("major")["gpa"].idxmax()
print(df.loc[best_rows, ["major", "name", "gpa"]])

# Discussion
# 1. Explain split → apply → combine.
# Split the 8 students into CS (3), DS (3), Math (2); apply mean to GPA in each subset; combine the three means into a Series indexed by major.
# 2. In which majors do women have higher mean GPA?
# CS (3.60 vs 3.28) and DS (3.58 vs 2.85). In Math, men have the higher mean (3.95 vs 3.78).
# 3. What changes if count is replaced by size?
# Here nothing changes because every name is present. count excludes missing values in the selected column; size counts all rows in each group.

# Problem 10: Combining Tables

# Step 1: Read student details and scores.
df = pd.read_csv(DATA / "students.csv")
scores = pd.read_csv(DATA / "scores.csv")

# Step 2: Use an inner join on id and calculate total scores.
merged = pd.merge(df[["id", "name"]], scores, on="id", how="inner")
merged["total"] = merged["python"] + merged["stats"]
print(merged.sort_values("total", ascending=False))

# Step 3: Use a left join to identify students without scores.
left = pd.merge(df[["id", "name"]], scores, on="id", how="left")
print("No scores yet:", left[left["python"].isna()]["name"].tolist())

# Step 4: Append the late arrivals and reset the row index.
new = pd.read_csv(DATA / "new_students.csv")
everyone = pd.concat([df, new], ignore_index=True)
print("Shape after concat:", everyone.shape)
print(everyone.tail(3))

# Discussion
# 1. Why is student 109 absent from both joins? Which how keeps 109?
# ID 109 is only in the scores table. A right join or outer join retains it.
# 2. What is the difference between merge and concat?
# merge combines records using a shared key such as id. concat stacks tables along an axis, here appending rows.
# 3. Why are some fields NaN for Nika and Piseth?
# The new_students.csv file does not have gender, age or city columns, so concat fills those fields with missing values rather than inventing them.
