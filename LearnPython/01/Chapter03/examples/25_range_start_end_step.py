"""
Chapter 3, Sections 3.13.1 — range()
Book pages 66–67

range(stop), range(start, stop), and range(start, stop, step)
generate integer sequences. The stop value is excluded.
"""

print("range(8):", list(range(8)))          # 0 to 7.
print("range(3, 9):", list(range(3, 9)))    # 3 to 8.
print("range(3, 40, 5):", list(range(3, 40, 5)))  # Step size is 5.

subjects = ["maths", "physics", "chemistry", "computer"]

# len(subjects) is 4, so range(len(subjects)) generates 0, 1, 2, 3.
for index in range(len(subjects)):
    print("Current subject:", subjects[index])
