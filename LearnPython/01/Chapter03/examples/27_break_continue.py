"""
Chapter 3, Sections 3.13.2–3.13.3 — break and continue
Book pages 68–69

break exits a loop. continue skips the rest of the current iteration.
"""

# Print the first five even numbers using break.
count = 2
while True:
    print("Even number:", count)
    count += 2

    if count >= 12:
        break  # Exit the loop when the next value reaches 12.

# Print even numbers from 1 to 9 using continue.
for number in range(1, 10):
    if number % 2 != 0:
        continue  # Skip odd numbers and continue with the next iteration.

    print("Even number from range:", number)
