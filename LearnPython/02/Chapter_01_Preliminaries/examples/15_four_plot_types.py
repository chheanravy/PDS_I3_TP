"""1.3.3 — Example 15: Four plot types."""

import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 2)
ax[0, 0].plot([1, 2, 3], [100, 150, 120])
ax[0, 1].bar(["Math", "Physics", "Python"], [85, 75, 95])
ax[1, 0].scatter([1, 2, 3, 4], [45, 55, 60, 75])
ax[1, 1].hist([45,50,55,60,65,70,70,75,80,80,85,90,95], bins=5)
fig.tight_layout()
from pathlib import Path
output_dir = Path("chapter01_outputs")
output_dir.mkdir(exist_ok=True)
plt.savefig(output_dir / "example_15.png", dpi=140, bbox_inches="tight")
print("Plot saved:", output_dir / "example_15.png")
plt.show()
