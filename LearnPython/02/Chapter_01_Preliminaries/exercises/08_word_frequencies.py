"""Chapter 01 — Exercise 08: Word frequencies."""

from collections import Counter
text = "data python data analytics python data"
counts = Counter(text.split())
print(counts)
print("Most common:", counts.most_common(1))
