# TP03 - Programming for Data Science - Group 2
# Members: Bouen Piseth, Cheng Sokvisal, Chhean Ravy, Heng Limhong, Hin Panha

from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent

# Problem 3: Build and Inspect the Student Table

# Step 1: Read the student table and print its dimensions.
df = pd.read_csv(DATA / "students.csv")
print("Shape:", df.shape)

# Step 2: Preview the first three rows.
print(df.head(3))

# Step 3: List the columns and count the students.
print("Columns:", df.columns.tolist())
print("Students:", len(df))

# Step 4: Describe the two meaningful numeric measures.
print(df[["age", "gpa"]].describe().round(2))

# Step 5: List majors and count students by major.
print("Majors:", df["major"].unique().tolist())
print(df["major"].value_counts())

# Discussion
# 1. What do the two numbers of df.shape mean?
# There are 8 rows (students) and 7 columns (variables).
# 2. Why does df.describe() include id, and is its mean meaningful?
# The ID has a numeric dtype, so pandas includes it by default. Its mean is not a meaningful student measure because IDs are identifiers.
# 3. What is the difference between unique() and value_counts()?
# unique() returns distinct values in order of appearance; value_counts() returns their frequencies, sorted by count by default.

# Problem 4: Selecting Columns and Rows

# Step 1: Select a single column and a list of columns.
df = pd.read_csv(DATA / "students.csv")
print(df["name"].tolist())
print(df[["name", "gpa"]].head(3))

# Step 2: Select labels 0 through 2 and two columns with loc.
print(df.loc[0:2, ["name", "major"]])

# Step 3: Select the last two rows and first three columns by position.
print(df.iloc[-2:, :3])

# Step 4: Extract the GPA of Malis as a scalar.
gpa = df.loc[df["name"] == "Malis", "gpa"].item()
print("GPA of Malis:", gpa)

# Step 5: Set name as the index and look up Rith’s city.
by_name = df.set_index("name")
print("Rith lives in", by_name.loc["Rith", "city"])

# Discussion
# 1. Why does loc[0:2] give three rows but iloc[0:2] only two?
# Label slices in loc include the end label; positional slices in iloc exclude the stop position.
# 2. Why double brackets in df[["name", "gpa"]]?
# The inner brackets create a list of column labels, and the outer brackets select those columns as a DataFrame.
# 3. What changed after set_index("name")?
# The name column becomes the row index and is removed from the ordinary columns by default. The original df remains unchanged because a new DataFrame was returned.
