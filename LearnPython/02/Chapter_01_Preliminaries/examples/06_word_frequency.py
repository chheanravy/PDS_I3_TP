"""1.1 — Example 06: Word frequency."""

from collections import Counter
text = "python data python science data python"
words = text.split()
frequency = Counter(words)
print(frequency)
