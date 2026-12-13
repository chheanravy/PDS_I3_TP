# TP03 - Programming for Data Science - Group 4
# Members: [Add and verify all group member names]

from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent

# Problem 7: Filling Missing Values

# Step 1: Read the survey and count missing values in each column.
survey = pd.read_csv(DATA / "survey.csv")
print("Missing per column:", survey.isna().sum().to_dict())

# Step 2: Identify incomplete rows and count complete rows.
holes = survey[survey.isna().any(axis=1)]
print("Rows with holes:", holes["name"].tolist())
print("dropna() keeps", len(survey.dropna()), "of", len(survey), "rows")

# Step 3: Fill missing ages with the median.
survey["age"] = survey["age"].fillna(survey["age"].median())

# Step 4: Fill missing GPA with the rounded mean and missing city with the mode.
survey["gpa"] = survey["gpa"].fillna(round(survey["gpa"].mean(), 2))
survey["city"] = survey["city"].fillna(survey["city"].mode()[0])

# Step 5: Display the clean data and count all remaining missing cells.
print(survey)
print("Missing values left:", survey.isna().sum().sum())

# Discussion
# 1. When is dropping rows better than filling them?
# Dropping can be reasonable when few rows are missing, missingness is not expected to bias the analysis, or the missing value is essential and cannot reasonably be estimated. Here it would lose half the students.
# 2. Why can the median be safer for age?
# The median is less affected by extreme ages than the mean.
# 3. What does mode() return, and why [0]?
# It returns a Series of the most frequent values, possibly several tied modes. [0] selects the first mode as a scalar. Here the mode is Phnom Penh.

# Problem 8: Duplicates and Messy Text

# Step 1: Count exact duplicated rows before cleaning.
reg = pd.read_csv(DATA / "registrations.csv")
print("Duplicated rows:", reg.duplicated().sum())

# Step 2: Standardise names and cities, then count duplicates again.
reg["name"] = reg["name"].str.strip().str.title()
reg["city"] = reg["city"].str.strip().str.title()
print("Duplicated rows:", reg.duplicated().sum())

# Step 3: Remove duplicates and reset the index.
reg = reg.drop_duplicates().reset_index(drop=True)
print(reg)

# Step 4: Compare text concatenation with numeric addition.
print("Sum as text :", reg["fee"].sum())
reg["fee"] = reg["fee"].str.replace("$", "", regex=False).astype(int)
print("Sum as number:", reg["fee"].sum())

# Discussion
# 1. Why were there no duplicates initially but two after cleaning?
# Different casing and surrounding spaces made matching records appear different. Normalising text reveals the duplicates.
# 2. Why use reset_index(drop=True)?
# Removing rows leaves gaps in the original index. Resetting creates sequential labels and drop=True prevents the old index from becoming a column.
# 3. Why was the text sum strange, and why remove $?
# Summing these strings concatenates them rather than adding their numeric values. The currency symbol is not a valid integer character, so remove it before conversion.
