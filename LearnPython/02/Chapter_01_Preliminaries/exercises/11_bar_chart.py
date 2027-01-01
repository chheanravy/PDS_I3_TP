"""Chapter 01 — Exercise 11: Bar chart."""

import matplotlib.pyplot as plt
subjects = ["Math", "Physics", "Python"]
scores = [80, 85, 95]
plt.figure(figsize=(6, 4))
plt.bar(subjects, scores, color=["#386cb0", "#48a9a6", "#e39d32"])
plt.title("Scores by subject")
plt.ylabel("Score")
plt.ylim(0, 100)
plt.tight_layout()
from pathlib import Path
output_dir = Path("chapter01_outputs")
output_dir.mkdir(exist_ok=True)
plt.savefig(output_dir / "exercise_11.png", dpi=140, bbox_inches="tight")
print("Plot saved:", output_dir / "exercise_11.png")
plt.show()
