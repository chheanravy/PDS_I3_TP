# TP03 - Programming for Data Science - Group 6
# Members: [Add and verify all group member names]

from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent

# Problem 11: Saving and Reading Files

# Step 1: Read students and create the output folder.
df = pd.read_csv(DATA / "students.csv")
out_dir = DATA / "output"
out_dir.mkdir(exist_ok=True)

# Step 2: Export without the index, read back and compare.
df.to_csv(out_dir / "students_copy.csv", index=False)
back = pd.read_csv(out_dir / "students_copy.csv")
print("CSV identical :", back.equals(df))

# Step 3: Write an Excel workbook with two sheets and verify the full table.
by_major = df.groupby("major")["gpa"].mean().round(2)
with pd.ExcelWriter(out_dir / "students.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="all", index=False)
    by_major.to_excel(writer, sheet_name="by_major")
sheets = pd.read_excel(out_dir / "students.xlsx", sheet_name=None)
print("Sheets         :", list(sheets))
print("Excel identical:", sheets["all"].equals(df))

# Step 4: Write honours students as JSON records and read them back.
honours = df[df["gpa"] >= 3.7]
honours.to_json(out_dir / "honours.json", orient="records", indent=2)
print("From JSON:", pd.read_json(out_dir / "honours.json")["name"].tolist())

# Step 5: Export with the index and inspect the first three column labels.
df.to_csv(out_dir / "with_index.csv")
print(pd.read_csv(out_dir / "with_index.csv").columns.tolist()[:3])

# Discussion
# 1. Where does Unnamed: 0 come from and how to avoid it?
# It comes from the unnamed row index saved into the CSV. Use index=False when the index is not needed.
# 2. How does honours.json differ from a CSV?
# JSON records contain objects with named keys for each student; CSV contains a header and comma-separated tabular rows.
# 3. Why use Path(__file__).parent in a script?
# It anchors paths to the script’s directory rather than the terminal working directory. In a notebook __file__ is usually unavailable, so this notebook uses Path.cwd().

# Problem 12: Your Own Module
# Steps 1 and 2: see sales_utils.py (standalone self-test).
# Step 3
import sales_utils as su
sales = su.load_sales(DATA / "sales.csv")
print(sales)
print(su.total_by_product(sales))
print("Best seller:", su.best_seller(sales))

# Discussion
# 1. When is the self-test printed and why?
# Only when sales_utils.py is run as the main program, because __name__ equals "__main__" then. On import, the module name is sales_utils and the guarded block is skipped.
# 2. What happens if sales_utils.py is moved to another folder?
# If the module is not on the Python import path and is not already cached, import raises ModuleNotFoundError: No module named 'sales_utils'. Keep the module in the same folder or configure the import path.
# 3. Why use a module?
# Reusable functions keep the main program small, avoid repeating code, and allow independent testing and maintenance.
