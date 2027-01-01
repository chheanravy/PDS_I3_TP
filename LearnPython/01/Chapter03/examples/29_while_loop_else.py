"""
Chapter 3, Section 3.14 — Iteration: while Statement
Book pages 71–72

The while loop's optional else block runs when the condition becomes False.
"""

count = 0

while count < 9:
    print("The count is:", count)
    count = count + 1  # Move toward the stopping condition.
else:
    print("The while condition is now False; the loop ended normally.")
