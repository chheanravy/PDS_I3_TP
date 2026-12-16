"""
Chapter 3, Section 3.13.2 — while Statement
Book page 68

A while loop repeats its body while its condition is True.
The counter must be updated to avoid an infinite loop.
"""

count = 0

while count < 6:
    print(count)
    count += 1  # Increase count by 1 on every repetition.
