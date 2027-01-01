"""Mini project — Example 29: Complete student-data workflow."""

import pandas as pd
import matplotlib.pyplot as plt
data = {"Name": ["Dara", "Sokha", "Bopha", "Vanna", "Dara", "Ravy"],
        "Class": ["A", "A", "B", "B", "A", "B"],
        "Score": [85, 90, 75, None, 85, 95]}
df = pd.DataFrame(data)
df = df.drop_duplicates()
df = df.dropna(subset=["Score"])
mean = df["Score"].mean()
median = df["Score"].median()
maximum = df["Score"].max()
minimum = df["Score"].min()
class_average = df.groupby("Class")["Score"].mean()
print(mean, median, maximum, minimum)
print(class_average)
plt.bar(df["Name"], df["Score"])
plt.ylim(0, 100)
plt.title("Student Examination Scores")
plt.xlabel("Student")
plt.ylabel("Score")
from pathlib import Path
output_dir = Path("chapter01_outputs")
output_dir.mkdir(exist_ok=True)
plt.savefig(output_dir / "example_29.png", dpi=140, bbox_inches="tight")
print("Plot saved:", output_dir / "example_29.png")
plt.show()
